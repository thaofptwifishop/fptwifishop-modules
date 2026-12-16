#!/usr/bin/env python3
# Build thank-you modules: python3 tools/build-cam-on.py
#   modules/thank-you/cam-on_copN.html (internet leads, 7h-23h Vietnam time switch)
#   modules/cam-on-ctv/cam-on_copN.html (collaborator leads). Slug must not contain "thank-you": GTM counts the Ads "Form" conversion there.
import os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEL = '<a class="camon__num ws1Link" href="tel:0933000870">0933 000 870</a>'
HIDE = 'section[data-id="379588"][data-id],section[data-id="379567"][data-id]{display:none}\n'
CSS = '''.w1-freecustom-copN .camon{width:100%;padding:4.8rem 0 6.4rem;background:rgb(243,245,251)}
.w1-freecustom-copN .camon__container{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.w1-freecustom-copN .camon__card{width:100%;max-width:64rem;margin:0 auto;padding:3.2rem;border-radius:1.6rem;background:rgb(255,255,255);box-shadow:0 .8rem 2.4rem rgba(30,50,120,.1);box-sizing:border-box}
.w1-freecustom-copN .camon__tick{display:flex;align-items:center;justify-content:center;width:6.4rem;height:6.4rem;margin:0 auto 1.6rem;border-radius:50%;background:rgb(21,128,61);color:rgb(255,255,255);font-size:3rem}
.w1-freecustom-copN .camon__title{margin:0 0 1.2rem;color:rgb(29,29,29);font-size:2.6rem;font-weight:700;line-height:1.35;text-align:center}
.w1-freecustom-copN .camon__lead{margin:0;color:rgb(31,42,68);font-size:1.7rem;line-height:1.6;text-align:center}
.w1-freecustom-copN .camon__lead--late{display:none}
.w1-freecustom-copN .camon__lead--js-off{display:none}
.w1-freecustom-copN .camon__lead--js-on{display:block}
.w1-freecustom-copN .camon__hl{color:rgb(194,65,12);font-weight:700}
.w1-freecustom-copN .camon__num{color:rgb(194,65,12);font-weight:700;text-decoration:none;white-space:nowrap}
.w1-freecustom-copN .camon__ask{margin:2rem 0 1rem;color:rgb(75,85,99);font-size:1.5rem;line-height:1.5;text-align:center}
.w1-freecustom-copN .camon__btns{display:flex;flex-wrap:wrap;justify-content:center}
.w1-freecustom-copN .camon__btnbox{width:calc(50% - 1.2rem);margin:0 .6rem}
.w1-freecustom-copN .camon__btn{display:flex;align-items:center;justify-content:center;width:100%;min-height:5rem;padding:.8rem 1rem;border:.2rem solid rgb(194,65,12);border-radius:1rem;background:rgb(194,65,12);color:rgb(255,255,255);font-size:1.6rem;font-weight:700;line-height:1.3;text-decoration:none;box-sizing:border-box}
.w1-freecustom-copN .camon__btn--zalo{border-color:rgb(0,91,224);background:rgb(255,255,255);color:rgb(0,91,224)}
.w1-freecustom-copN .camon__icon{margin-right:.8rem;font-size:1.6rem}
.w1-freecustom-copN .camon__sub{margin:2.8rem 0 1.2rem;padding-top:2.4rem;border-top:.1rem solid rgb(227,230,238);color:rgb(29,29,29);font-size:1.8rem;font-weight:700;line-height:1.4}
.w1-freecustom-copN .camon__steps{margin:0;padding:0;list-style:none}
.w1-freecustom-copN .camon__step{display:flex;align-items:center;margin:0 0 1.2rem;list-style:none}
.w1-freecustom-copN .camon__no{display:flex;align-items:center;justify-content:center;width:3.2rem;min-width:3.2rem;height:3.2rem;margin-right:1.2rem;border-radius:50%;background:rgb(255,241,230);color:rgb(194,65,12);font-size:1.5rem;font-weight:700}
.w1-freecustom-copN .camon__steptext{min-width:0;color:rgb(31,42,68);font-size:1.6rem;line-height:1.5}
.w1-freecustom-copN .camon__prep{margin:2rem 0 0;padding:1.4rem 1.6rem;border-radius:1rem;background:rgb(255,247,240);color:rgb(31,42,68);font-size:1.5rem;line-height:1.6}
.w1-freecustom-copN .camon__strong{font-weight:700}
@media only screen and (max-width:767px){
.w1-freecustom-copN .camon{padding:2rem 0 4rem}
.w1-freecustom-copN .camon__card{padding:2.4rem 1.6rem}
.w1-freecustom-copN .camon__tick{width:5.6rem;height:5.6rem;margin-bottom:1.2rem;font-size:2.6rem}
.w1-freecustom-copN .camon__title{font-size:2.2rem}
.w1-freecustom-copN .camon__lead{font-size:1.6rem}
.w1-freecustom-copN .camon__btnbox{width:calc(50% - .8rem);margin:0 .4rem}
.w1-freecustom-copN .camon__btn{font-size:1.5rem}
}
'''
JS = '''<script>
(function(){
var OPEN = 7;
var CLOSE = 23;
var EDIT_URL = /EditViewLight/i;
function isEdit(){ if(EDIT_URL.test(location.href)){ return true; } try { return !!(window.top && window.top !== window && EDIT_URL.test(window.top.location.href)); } catch(e){ return false; } }
function hourVN(){ return (new Date().getUTCHours() + 7) % 24; }
function init(){
if(isEdit()){ return; }
var h = hourVN();
var late = h >= CLOSE || h < OPEN;
var list = document.querySelectorAll('.camon');
for(var i = 0; i < list.length; i++){
var a = list[i].querySelector('.camon__lead--now');
var b = list[i].querySelector('.camon__lead--late');
if(!a || !b){ continue; }
a.classList.toggle('camon__lead--js-off', late);
b.classList.toggle('camon__lead--js-on', late);
}
}
function destroy(){ }
window.camon = { init: init, destroy: destroy };
init();
})();
</script>
'''


def btn(kind):
    if kind == 'call':
        return '<a class="camon__btn ws1Link" href="tel:0933000870"><i class="camon__icon fas fa-phone-alt" aria-hidden="true"></i><span class="camon__btntext allowedit">Gọi ngay</span></a>'
    return '<a class="camon__btn camon__btn--zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="noopener"><i class="camon__icon fas fa-comment-dots" aria-hidden="true"></i><span class="camon__btntext allowedit">Nhắn Zalo</span></a>'


def page(title, lead, ask, btns, extra='', css='', js=''):
    b = ''.join('<div class="camon__btnbox ws1adsitem%s">%s</div>' % (' ws1NoDelete' if i == 0 else '', btn(k)) for i, k in enumerate(btns))
    return ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
            '<div class="camon"><div class="camon__container ws1DefaultWidth"><div class="camon__card">\n'
            '<div class="camon__tick"><i class="camon__check fas fa-check" aria-hidden="true"></i></div>\n'
            '<h1 class="camon__title ws1Name">' + title + '</h1>\n' + lead +
            '<p class="camon__ask allowedit">' + ask + '</p>\n<div class="camon__btns">' + b + '</div>\n' + extra +
            '</div></div></div>\n<style>\n' + CSS + css + '</style>\n' + js)


def steps(items):
    return '<ol class="camon__steps">' + ''.join(
        '<li class="camon__step ws1adsitem%s"><span class="camon__no allowedit">%d</span><span class="camon__steptext allowedit">%s</span></li>' % (' ws1NoDelete' if i == 0 else '', i + 1, s)
        for i, s in enumerate(items)) + '</ol>\n'


KH = page('Đã nhận thông tin của bạn',
          '<p class="camon__lead camon__lead--now allowedit">FPT Telecom sẽ gọi lại <span class="camon__hl">trong vòng 5 phút</span> từ số ' + TEL + '. Bạn để ý điện thoại giúp nhé.</p>\n'
          '<p class="camon__lead camon__lead--late allowedit">Nhân viên FPT Telecom sẽ liên hệ lại với bạn <span class="camon__hl">vào lúc 7h sáng</span> từ số ' + TEL + '. Bạn để ý điện thoại giúp nhé.</p>\n',
          'Cần gấp? Liên hệ ngay:', ['call', 'zalo'],
          '<h2 class="camon__sub ws1Name">Các bước tiếp theo</h2>\n' +
          steps(['Gọi xác nhận địa chỉ và gói cước', 'Hẹn giờ lắp', 'Kỹ thuật đến lắp, ký biên bản điện tử']) +
          '<p class="camon__prep allowedit"><span class="camon__strong">Bạn chuẩn bị sẵn:</span> CCCD (địa chỉ cũ hay mới đều được) và địa chỉ lắp.</p>\n',
          HIDE, JS)
CTV = page('Đã nhận đăng ký cộng tác viên',
           '<p class="camon__lead allowedit">FPT Telecom sẽ liên hệ với bạn sớm nhất qua số ' + TEL + '.</p>\n',
           'Cần trao đổi ngay:', ['zalo', 'call'])
for slug, h in (('thank-you', KH), ('cam-on-ctv', CTV)):
    os.makedirs(os.path.join(R, 'modules', slug), exist_ok=True)
    open(os.path.join(R, 'modules', slug, 'cam-on_copN.html'), 'w', encoding='utf-8').write(h)
