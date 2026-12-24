#!/usr/bin/env python3
# Hero of a package landing page: python3 tools/build-goi-dau-trang.py  -> modules/goi-sky-fpt/dau-trang_copN.html
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
D = json.load(open('data/tinh-ho-chi-minh.json')); G = D['nhom'][D['mac_dinh']]['gia']
C = json.load(open('data/chung.json'))
d = lambda v: format(v, ',').replace(',', '.') + 'đ'
IMG = ('/Files/224/hai-modem-wifi-fpt-tren-ke-go.jpg', 'Hai modem WiFi 6 AX3000CV2 của gói Sky F1 đặt trên kệ tivi', 1536, 1024)
P = '.w1-freecustom-copN .gsky'
css = '''
{{width:100%;box-sizing:border-box;padding:4rem 0 4.4rem;background:#fff7f0;color:#1f2a44}}
{__container}{{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}}
{__main}{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between}}
{__content}{{width:50%}}
{__title}{{margin:0 0 1.2rem;color:#1d1d1d;font-size:3.6rem;font-weight:700;line-height:1.25}}
{__desc}{{margin:0 0 1.8rem;color:#4b5563;font-size:1.6rem;line-height:1.6}}
{__price}{{margin:0 0 1.8rem;color:#1d1d1d;font-size:1.6rem;line-height:1.4}}
{__num}{{color:#c2410c;font-size:3.2rem;font-weight:700}}
{__list}{{margin:0 0 2rem;padding:0;list-style:none}}
{__item}{{margin:0 0 .8rem;padding-left:1.4rem;border-left:.3rem solid #fdba8c;font-size:1.6rem;line-height:1.5;list-style:none}}
{__cta}{{display:flex;flex-wrap:wrap}}
{__btn}{{display:flex;align-items:center;justify-content:center;min-height:5.2rem;margin:0 1.2rem 1rem 0;padding:.8rem 2.6rem;border:.15rem solid #c2410c;border-radius:1rem;background:#c2410c;color:#fff;font-size:1.7rem;font-weight:700;text-align:center;text-decoration:none;box-sizing:border-box}}
{__btn--line}{{background:#fff;color:#c2410c}}
{__media}{{width:46%}}
{__pic}{{width:100%;margin:0;border-radius:1.6rem;overflow:hidden;background-size:cover;background-position:center}}
{__img}{{display:block;width:100%;height:auto;opacity:1}}
{__cap}{{margin:.8rem 0 0;color:#5b6475;font-size:1.35rem;line-height:1.5;text-align:center}}
@media only screen and (max-width:991px){{
{__content}{{width:100%}}
{__media}{{width:100%;margin-top:2rem}}
}}
@media only screen and (max-width:767px){{
{}{{padding:2.4rem 0 2.8rem}}
{__title}{{font-size:2.6rem}}
{__desc}{{margin-bottom:1.2rem;font-size:1.5rem}}
{__num}{{font-size:2.6rem}}
{__btn}{{width:calc(50% - .5rem);margin:0;padding:.6rem;font-size:1.5rem}}
{__cta}{{justify-content:space-between}}
}}'''.strip()
import re
css = P + css.replace('{{', '\0').replace('}}', '\1').replace('\n{}', '\n' + P)
css = re.sub(r'\{(__[\w-]+)\}', lambda m: P + m.group(1), css).replace('\0', '{').replace('\1', '}')
html = f'''<div class="gsky" role="main"><div class="gsky__container ws1DefaultWidth"><div class="gsky__main">
<div class="gsky__content">
<h1 class="gsky__title ws1Name">Gói Sky FPT: Internet 1 Gbps, kèm modem WiFi 6</h1>
<p class="gsky__desc ws1Des">Gói Sky tải xuống tới 1 Gbps, tải lên 300 Mbps. Nhà có lầu chọn bản F1, F2, F3 để có thêm Mesh WiFi. Cần xem truyền hình thì chọn Combo Sky.</p>
<p class="gsky__price"><span class="gsky__num allowedit">Từ {d(G['SKY'])}</span>/tháng, tuỳ khu vực</p>
<ul class="gsky__list">
<li class="gsky__item ws1adsitem ws1NoDelete"><span class="gsky__text allowedit">Combo Sky kèm FPT Play V.VIP từ {d(G['COMBO SKY V.VIP'])}/tháng</span></li>
<li class="gsky__item ws1adsitem"><span class="gsky__text allowedit">Phí hoà mạng {d(C['phi_hoa_mang'])} đóng 1 lần, không đặt cọc</span></li>
<li class="gsky__item ws1adsitem"><span class="gsky__text allowedit">Trả trước 12 tháng được tặng 1 tháng cước</span></li>
</ul>
<div class="gsky__cta"><a class="gsky__btn gsky-go ws1Link" href="#tinh-gia">Tính giá &amp; đăng ký</a><a class="gsky__btn gsky__btn--line ws1Link" href="tel:0933000870">Gọi 0933 000 870</a></div>
</div>
<div class="gsky__media"><figure class="gsky__pic ws1Img" data-name="img" style="background-image:url('{IMG[0]}')"><img class="gsky__img" src="{IMG[0]}" alt="{IMG[1]}" width="{IMG[2]}" height="{IMG[3]}" fetchpriority="high"></figure>
<p class="gsky__cap allowedit">Mỗi tầng 1 thiết bị WiFi 6: Sky có 1, Sky F1 có 2, F2 có 3, F3 có 4.</p></div>
</div></div></div>'''
js = '''(function () {
  if (window.gskyDau && window.gskyDau.destroy) { window.gskyDau.destroy(); }
  var go = function (e) {
    var b = e.target.closest && e.target.closest('.gsky-go'), t = document.querySelector('.tgoi');
    if (!b || !t || /EditViewLight/i.test(location.href) || b.closest('.divWs1LightMainFrame')) { return; }
    e.preventDefault();
    window.scrollTo({ top: t.getBoundingClientRect().top + window.pageYOffset - 70, behavior: 'smooth' });
  };
  document.addEventListener('click', go);
  window.gskyDau = { init: function () { }, destroy: function () { document.removeEventListener('click', go); } };
})();'''
out = f'<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n{css}\n</style>\n{html}\n<script>\n{js}\n</script>\n'
f = 'modules/goi-sky-fpt/dau-trang_copN.html'
open(f, 'w', encoding='utf-8').write(out); print(f, len(out.encode()))
