#!/usr/bin/env python3
# Compare tables of a package landing page: python3 tools/build-goi-so-sanh.py  -> modules/goi-sky-fpt/so-sanh_copN.html
# Light styles every td/th (width 5rem, height 2rem, border, overflow auto) -> each cell class resets them.
# Price ranges = min-max over every price group of the 34 provinces (data/tinh-*.json).
import glob, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
C = json.load(open('data/chung.json'))
G = [n['gia'] for f in sorted(glob.glob('data/tinh-*.json')) for n in json.load(open(f))['nhom'].values()]
KM = next(k for k in C['dot_khuyen_mai'] if k['ma'] == 'FTEL30')
# Promo line: hidden by CSS, JS shows it only from tu to den (GMT+7), so it disappears by itself after den.
KM_CHU = '<strong>Giảm 30% cước tháng 12/2026 và tháng 1/2027</strong> cho khách đăng ký mới gói Combo đến hết ' + '/'.join(KM['den'].split('-')[::-1]) + '. Đăng ký tháng 1 được giảm cước tháng 1.'
SAN = {'SKY': 195000}  # Thao 22/12: common pages say "from 195.000d" although a few places are 190.000d
d = lambda v: format(v, ',').replace(',', '.') + 'đ'


def gia(ma):
    v = [g[ma] for g in G if g.get(ma)]
    return d(max(min(v), SAN.get(ma, 0))) + ' – ' + d(max(v))


TT = 'Trả sau, trả trước 3, 6, 12 tháng'
F = 'Trả trước 3, 6, 12 tháng'
NET = [('SKY', 'Sky', '1 Modem', 'Nhà trệt', TT),
       ('SKY F1', 'Sky F1', '1 Modem + 1 Mesh', 'Nhà 1 trệt 1 lầu', F),
       ('SKY F2', 'Sky F2', '1 Modem + 2 Mesh', 'Nhà 1 trệt 2 lầu', F),
       ('SKY F3', 'Sky F3', '1 Modem + 3 Mesh', 'Nhà 1 trệt 3 lầu trở lên', F)]
TV = [('COMBO SKY V.VIP', 'Combo Sky', '1 Modem', 'Nhà trệt', TT),
      ('COMBO SKY F1 V.VIP', 'Combo Sky F1', '1 Modem + 1 Mesh', 'Nhà 1 trệt 1 lầu', F)]
HEAD = ['Phiên bản', 'Thiết bị WiFi 6', 'Hợp với', 'Cách trả cước', 'Giá mỗi tháng']


def bang(rows, dv):
    o = '<table class="gskc__table"><thead class="gskc__thead"><tr class="gskc__hrow">' + ''.join(
        f'<th class="gskc__th allowedit" scope="col">{h}</th>' for h in HEAD) + '<th class="gskc__th" scope="col"><span class="gskc__sr">Chọn gói</span></th></tr></thead>\n<tbody class="gskc__tbody">\n'
    for i, (ma, ten, tb, nha, tra) in enumerate(rows):
        cell = lambda k, v: f'<td class="gskc__td"><span class="gskc__label allowedit">{HEAD[k]}</span><span class="gskc__val allowedit">{v}</span></td>'
        o += (f'<tr class="gskc__row ws1adsitem{"" if i else " ws1NoDelete"}"><th class="gskc__name" scope="row"><span class="gskc__ten allowedit">{ten}</span></th>'
              + cell(1, tb) + cell(2, nha) + cell(3, tra)
              + f'<td class="gskc__td"><span class="gskc__label allowedit">{HEAD[4]}</span><span class="gskc__gia allowedit">{gia(ma)}</span></td>'
              + f'<td class="gskc__act"><a class="gskc__btn ws1Link" href="#tinh-gia" data-code="{dv}" data-value="{ma}" aria-label="Tính giá gói {ten}">Tính giá</a></td></tr>\n')
    return o + '</tbody></table>'


css = '''
.gskc{width:100%;box-sizing:border-box;padding:4.4rem 0;background:#fff;color:#1f2a44}
.gskc__container{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.gskc__title{margin:0 0 1rem;color:#1d1d1d;font-size:2.8rem;font-weight:700;line-height:1.3}
.gskc__title--two{margin-top:4rem}
.gskc__desc{margin:0 0 1.8rem;max-width:84rem;color:#4b5563;font-size:1.6rem;line-height:1.6}
.gskc__table{width:100%;border-collapse:collapse;border-top:.2rem solid #c2410c}
.gskc__th{width:auto;height:auto;overflow:visible;border:0;padding:1.2rem;background:#fff7f0;color:#1d1d1d;font-size:1.5rem;font-weight:700;line-height:1.4;text-align:left}
.gskc__sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}
.gskc__row{border-bottom:.1rem solid #e5e7eb}
.gskc__name{width:15%;height:auto;overflow:visible;border:0;padding:1.6rem 1.2rem;text-align:left;vertical-align:middle}
.gskc__ten{color:#1d1d1d;font-size:1.8rem;font-weight:700;line-height:1.4}
.gskc__td{width:auto;height:auto;overflow:visible;border:0;padding:1.6rem 1.2rem;font-size:1.6rem;line-height:1.5;vertical-align:middle}
.gskc__label{display:none}
.gskc__gia{color:#c2410c;font-size:1.7rem;font-weight:700;white-space:nowrap}
.gskc__act{width:12rem;height:auto;overflow:visible;border:0;padding:1.2rem 0;text-align:right;vertical-align:middle}
.gskc__btn{display:inline-block;min-width:11rem;padding:1.1rem 1.4rem;border:.15rem solid #c2410c;border-radius:1rem;background:#fff;color:#c2410c;font-size:1.5rem;font-weight:700;line-height:1.3;text-align:center;text-decoration:none;box-sizing:border-box}
.gskc__km{display:none;margin:0 0 1.8rem;padding:1.2rem 1.6rem;border-radius:1rem;background:#fff1e6;color:#9a3412;font-size:1.6rem;line-height:1.5}
.gskc__km--js-on{display:block}
.gskc__tel{color:#c2410c;font-weight:700;text-decoration:none}
.gskc__note{margin:1.4rem 0 0;color:#4b5563;font-size:1.5rem;line-height:1.6}
@media only screen and (max-width:767px){
.gskc{padding:2.8rem 0}
.gskc__title{font-size:2.2rem}
.gskc__title--two{margin-top:3.2rem}
.gskc__desc{margin-bottom:1.4rem;font-size:1.5rem}
.gskc__table{display:block;border-top:0}
.gskc__thead{display:none}
.gskc__tbody{display:block}
.gskc__row{display:block;height:auto;margin:0 0 1.2rem;padding:1.4rem;border:.1rem solid #e5e7eb;border-radius:1.2rem}
.gskc__name{display:block;box-sizing:border-box;width:100%;padding:0 0 .6rem}
.gskc__td{display:flex;width:100%;box-sizing:border-box;justify-content:space-between;padding:.5rem 0;font-size:1.5rem}
.gskc__label{display:block;width:36%;color:#5b6475}
.gskc__val{width:62%;text-align:right}
.gskc__gia{width:auto;font-size:1.6rem;text-align:right}
.gskc__act{display:block;box-sizing:border-box;width:100%;padding:1rem 0 0}
.gskc__btn{display:block;width:100%}
}'''.strip()
css = re.sub(r'^\.gskc', '.w1-freecustom-copN .gskc', css, flags=re.M)
html = f'''<div class="gskc"><div class="gskc__container ws1DefaultWidth">
<h2 class="gskc__title ws1Name">Sky, Sky F1, F2, F3 khác nhau thế nào?</h2>
<p class="gskc__desc ws1Des">Cả 4 bản cùng tốc độ 1 Gbps tải xuống, 300 Mbps tải lên. Khác nhau ở số Mesh WiFi đi kèm, bạn chọn theo số tầng của nhà. Xem thêm cách <a class="gskc__tel ws1Link" href="/chon-goi-sky-f1-f2-f3-theo-so-tang">chọn gói Sky theo số tầng</a>.</p>
{bang(NET, 'net')}
<p class="gskc__note allowedit">Giá tuỳ khu vực, đã gồm VAT. Bản F2, F3 chỉ có ở một số nơi, gọi <a class="gskc__tel ws1Link" href="tel:{C['hotline']['tel']}">{C['hotline']['so']}</a> để kiểm tra nơi bạn ở. Đang dùng Sky mà muốn thêm Mesh thì chuyển lên F1 được.</p>
<h2 class="gskc__title gskc__title--two ws1Name">Combo Sky: Internet kèm truyền hình FPT Play</h2>
<p class="gskc__desc ws1Des">Tốc độ Internet giống gói Sky, thêm truyền hình FPT Play gói V.VIP. Nhà hay xem bóng đá, phim trên tivi thì chọn combo.</p>
<p class="gskc__km allowedit">{KM_CHU}</p>
{bang(TV, 'tv')}
<p class="gskc__note allowedit">Smart TV từ năm 2018 xem được bằng ứng dụng FPT Play. Tivi đời cũ gắn thêm FPT Play Box {d(C['gia_chung']['FPT Play Box'])}. Combo Sky F2, F3 tuỳ khu vực, bạn gọi <a class="gskc__tel ws1Link" href="tel:{C['hotline']['tel']}">{C['hotline']['so']}</a> để kiểm tra.</p>
</div></div>'''
js = '''(function () {
  if (window.gskySo && window.gskySo.destroy) { window.gskySo.destroy(); }
  var pick = function (t, k, v) {
    var b = Array.prototype.filter.call(t.querySelectorAll('button'), function (x) { return x.getAttribute('data-' + k) === v; })[0];
    if (b) { b.click(); }
  };
  var go = function (e) {
    var b = e.target.closest && e.target.closest('.gskc__btn'), t = document.querySelector('.tgoi');
    if (!b || !t || /EditViewLight/i.test(location.href) || b.closest('.divWs1LightMainFrame')) { return; }
    e.preventDefault();
    pick(t, 'dv', b.getAttribute('data-code'));
    pick(t, 'goi', b.getAttribute('data-value'));
    window.scrollTo({ top: t.getBoundingClientRect().top + window.pageYOffset - 70, behavior: 'smooth' });
  };
  var init = function () {
    var t = new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10), ed = /EditViewLight/i.test(location.href);
    try { ed = ed || /EditViewLight/i.test(window.top.location.href); } catch (e) { }
    document.querySelectorAll('.gskc__km').forEach(function (k) { k.classList.toggle('gskc__km--js-on', ed || (t >= '__TU__' && t <= '__DEN__')); });
  };
  init();
  document.addEventListener('click', go);
  window.gskySo = { init: init, destroy: function () { document.removeEventListener('click', go); } };
})();'''.replace('__TU__', KM['tu']).replace('__DEN__', KM['den'])
out = f'<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n{css}\n</style>\n{html}\n<script>\n{js}\n</script>\n'
f = 'modules/goi-sky-fpt/so-sanh_copN.html'
open(f, 'w', encoding='utf-8').write(out); print(f, len(out.encode()))
