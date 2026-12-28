#!/usr/bin/env python3
# Test the Light browser helpers (light-tools.js, seo/trang.js, lp.js) against a FAKE Light server. Nothing touches the real site.
#   python3 tools/thu-light.py          run before pushing any change of those files (cloud container: needs playwright + chrome)
import json
import os
import re
import sys
import urllib.parse as up

from playwright.sync_api import sync_playwright

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = 'https://fptwifishop.vn'
SHA = 'a' * 40
MENU, FOOT = '1203138', '1192274'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()

# fake editor: same class names and the same quirks as Light (selected module by click, code box, apply, save; saves the DOM after its JS ran)
EDIT = '''<!DOCTYPE html><body><div class="ws1DownBarQLGD">QL</div><div class="btnLp1SaveRight">LƯU</div><div class="chen"><span>Chèn code vào module</span></div>
<div class="ws-right-menu__items__item">Giao diện module tự do</div><div class="wsLeftMenuBoxBtnUseModule">Dùng</div><div id="pop"></div>
<iframe class="ws1LightMainFrame" src="/__trong?url=%s" style="width:1200px;height:700px"></iframe><script>
var sel=null,F=function(){return document.querySelector('.ws1LightMainFrame').contentDocument},lan=0;
window.addEventListener('message',function(e){sel=e.data});
document.querySelector('.chen').onclick=function(){var s=F().querySelector('.w1-freecustom-'+sel);document.querySelector('#pop').innerHTML='<textarea class="ws1EditorInputCustom"></textarea><div class="ws1-editfrontright__editor__popcode__btns__btn">ÁP DỤNG</div>';
 document.querySelector('.ws1EditorInputCustom').value=s?s.querySelector('.ws1FreeCustomGroup').innerHTML:'';
 document.querySelector('.ws1-editfrontright__editor__popcode__btns__btn').onclick=function(){lan++;var hong=%s;if(hong.indexOf(sel)>=0)return;var g=s.querySelector('.ws1FreeCustomGroup');g.innerHTML=document.querySelector('.ws1EditorInputCustom').value;
  g.querySelectorAll('script:not([type])').forEach(function(x){var n=F().createElement('script');n.textContent=x.textContent;x.replaceWith(n)})}};
document.querySelector('.wsLeftMenuBoxBtnUseModule').onclick=function(){fetch('/__them?url=%s',{method:'POST'}).then(function(r){return r.text()}).then(function(h){F().querySelector('.light-main').insertAdjacentHTML('beforeend',h)})};
document.querySelector('.btnLp1SaveRight').onclick=function(){if(!confirm('Lưu?'))return;var o={};F().querySelectorAll('section.w1-freecustom').forEach(function(s){o[s.dataset.id]=s.querySelector('.ws1FreeCustomGroup').innerHTML});fetch('/__luu?url=%s',{method:'POST',body:JSON.stringify(o)})};
</script></body>'''


class May:
    """state of the fake site"""

    def __init__(s):
        s.trang, s.gan, s.sm, s.ghi, s.hong, s.dem, s.chuyen = {}, {MENU: '', FOOT: ''}, {811: ',', 863: ','}, [], {}, 500, {}
        s.file, s.khong_anh = {}, set()
        s.hc, s.hc_hong = {}, None  # site-wide head code; hc_hong(value) = what a misbehaving Light stores instead
        for i in range(60):
            s.sm[811] += 'blog-%d,' % i
            s.sm[863] += 'blog-%d,' % i
        for i in range(1, 400):
            s.gan[MENU] += (',' if i == 1 else '') + 'blog-%d,' % i
        s.gan[FOOT] = s.gan[MENU]

    def moi(s, slug, mods=(), head='', **k):
        s.dem += 1
        s.trang[slug] = dict(dict(id=str(s.dem), title=slug, des='', robots='index,follow', img='', ten=slug, canonical=G + '/' + slug, head=head, mods=[]), **k)
        for cop, html in mods:
            s.trang[slug]['mods'].append([str(s.dem * 100 + len(s.trang[slug]['mods'])), cop, html, len(s.trang[slug]['mods']) + 5])
        return s.trang[slug]

    def html(s, slug, sua=False):
        t = s.trang[slug]
        o = [(m[3], '<section class="w1-freecustom w1-freecustom-%s" data-id="%s" data-position="%d"><div class="ws1FreeCustomGroup">%s</div></section>' % (m[1], m[0], m[3], m[2])) for m in t['mods']]
        for k, ten, pos in ((MENU, 'menu', -11), (FOOT, 'footer', 13)):
            if ',landing-%s,' % t['id'] in s.gan[k]:
                o.append((pos, '<section class="w1-shared" data-id="%s" data-position="%d">%s</section>' % (k, pos, ten)))
        js = '<script>document.addEventListener("click",function(e){var s=e.target.closest("section.w1-freecustom");if(s)parent.postMessage(s.className.match(/cop\\d+/)[0],"*")})</script>' if sua else ''
        return ('<!DOCTYPE html><html><head><title>%s</title><meta name="description" content="%s"><meta name="robots" content="%s"><link rel="canonical" href="%s"><meta property="og:image" content="%s/%s">%s</head>'
                '<body><div class="light-main" data-pageid="landing-%s">%s</div>%s</body></html>') % (t['title'], t['des'], t['robots'], t['canonical'], G, t['img'], s.hc.get('HeadCode', '').replace('\n', '\r\n') + t['head'], t['id'], ''.join(x for _, x in sorted(o, key=lambda z: z[0])), js)

    def ql(s):
        rows = ''.join('<tr data-id="%s" data-slug="%s"><td><a href="/%s">%s</a></td><td><span class="mn1UpdateCategoryBtn">Sửa</span></td></tr>' % (t['id'], k, k, t['ten']) for k, t in s.trang.items())
        return '''<!DOCTYPE html><body><table>%s</table><span class="mn1LabelCreateNew">Tạo mới</span><div id="form"></div><script>
var T=%s;function mo(t,id){document.querySelector('#form').innerHTML='<input id="ID"><div><div class="mn1NameDiv" contenteditable></div><input id="Name"></div><div><div class="mn1DesCateDiv" contenteditable></div><input id="Des"></div><input id="Url" class="mn1InputUrl"><input id="Canonical" class="mn1InputCanonial"><input id="Img"><select id="Robots" class="mn1SelectRobots" name="Robots"><option>index,follow</option><option>noindex,follow</option></select><input name="Metatitle" class="mn1InputMetaTitle"><input name="MetaDes" class="mn1InputMetaDes"><textarea id="Script" class="mn1Script"></textarea><div class="mn1SubmitCreateBtn">CẬP NHẬT</div>';
 var q=function(x){return document.querySelector(x)};q('#ID').value=id||'';if(t){q('#Name').value=t.ten;q('.mn1NameDiv').innerHTML=t.ten;q('#Des').value=t.des;q('.mn1DesCateDiv').innerHTML=t.des;q('#Url').value=t.slug;q('#Canonical').value=t.canonical;q('#Img').value=t.img;q('#Robots').value=t.robots;q('[name=Metatitle]').value=t.title;q('[name=MetaDes]').value=t.des;q('#Script').value=t.head}
 q('.mn1SubmitCreateBtn').onclick=function(){if(!confirm('Lưu?'))return;var o={};['ID','Name','Des','Url','Canonical','Img','Robots','Script'].forEach(function(k){o[k]=q('#'+k).value});o.title=q('[name=Metatitle]').value;o.md=q('[name=MetaDes]').value;fetch('/__trang',{method:'POST',body:JSON.stringify(o)}).then(function(){location.reload()})}}
document.querySelectorAll('.mn1UpdateCategoryBtn').forEach(function(b){b.onclick=function(){var r=b.closest('tr');setTimeout(function(){mo(T[r.dataset.slug],r.dataset.id)},200)}});
document.querySelector('.mn1LabelCreateNew').onclick=function(){mo(null)};
</script></body>''' % (rows, json.dumps({k: dict(t, slug=k) for k, t in s.trang.items()}).replace('</', '<\\/'))

    def xu_ly(s, route):
        q = route.request
        u = up.urlsplit(q.url)
        p, a = u.path, dict(up.parse_qsl(u.query, keep_blank_values=True))
        ok = lambda b, t='text/html; charset=utf-8', c=200: route.fulfill(status=c, content_type=t, body=b, headers={'access-control-allow-origin': '*'})
        if u.netloc == 'raw.githubusercontent.com':
            f = p.split('/', 4)[4]
            if f in s.file:
                return ok(s.file[f], 'text/plain; charset=utf-8')
            return ok(rd(f), 'text/plain; charset=utf-8') if os.path.exists(os.path.join(R, f)) else ok('404', c=404)
        if u.netloc != 'fptwifishop.vn':
            return route.abort()
        body = q.post_data or ''
        form = lambda k: (re.search(r'name="%s"\r\n\r\n(.*?)\r\n--' % k, body, re.S) or [None, None])[1]
        if q.method == 'POST':
            s.ghi.append((p, a.get('url') or form('url') or form('adsID') or form('ID') or ''))
        if p == '/EditViewLight':
            x = up.quote(a['url'])
            hong = s.hong.pop(a['url'], [])
            return ok(EDIT % (x, json.dumps(hong), x, x))
        if p == '/__trong':
            return ok(s.html(a['url'], True))
        if p == '/__them':
            s.dem += 1
            m = [str(s.dem * 100), 'cop%d' % s.dem, '', 2000]
            s.trang[a['url']]['mods'].append(m)
            return ok('<section class="w1-freecustom w1-freecustom-%s" data-id="%s" data-position="2000"><div class="ws1FreeCustomGroup"></div></section>' % (m[1], m[0]))
        if p == '/__luu':
            for i, h in json.loads(body).items():
                for m in s.trang[a['url']]['mods']:
                    if m[0] == i:
                        m[2] = h
            return ok('1')
        if p == '/Light1NoSession/ChangeModulePosition':
            for i, v in json.loads(form('dataPosition')).items():
                for t in s.trang.values():
                    for m in t['mods']:
                        if m[0] == i:
                            m[3] = int(v)
            return ok('1')
        if p == '/Light1Ads/AddShareModule':
            return ok('<input class="mn1StringProductID" value="%s">' % s.gan[a['adsID']])
        if p == '/Light1Ads/UpdateModuleShared':
            s.gan[form('adsID')] = form('moduleSharedID')
            return ok('1')
        if p == '/Light1Redirect/ManageRedirect':
            return ok('<input class="mn1OriginSource"><input class="mn1OriginTo"><button class="mn1RedirectBtn">OK</button><script>document.querySelector(".mn1RedirectBtn").onclick=function(){var v=function(c){return document.querySelector(c).value};if(confirm("Bạn chắc chắn thêm chuyển hướng không?"))fetch("/__301",{method:"POST",body:JSON.stringify([v(".mn1OriginSource"),v(".mn1OriginTo")])}).then(function(){location.reload()})}</script>')
        if p == '/__301':
            x = json.loads(body)
            s.chuyen[x[0]] = x[1]
            return ok('1')
        if p == '/Light1Sitemap/AddPageToSitemap':
            return ok('<input class="mn1StringPageID" value="%s">' % s.sm[int(a['sitemapID'])])
        if p == '/Light1Sitemap/SavePageToSiteMapJS':
            s.sm[int(form('ID'))] = form('stringPageID')
            return ok('1')
        if p in ('/Light1Ads/ClearCacheByUrlJS', '/Light1NoSession/ClearCacheJS'):
            return ok('1')
        if p == '/Light1Domain/ManageClientCode':
            if q.method == 'POST':
                v = {k: x.replace('\r\n', '\n') for k, x in up.parse_qsl(body, keep_blank_values=True)}
                if s.hc_hong:
                    v['HeadCode'] = s.hc_hong(v['HeadCode'])
                s.hc = v
            e = lambda x: x.replace('&', '&amp;').replace('<', '&lt;')
            return ok('<!DOCTYPE html><body><form class="mn1Form" method="post">%s</form><button class="mn1SubmitClientCode">Lưu</button><script>document.querySelector(".mn1SubmitClientCode").onclick=function(){if(confirm("Bạn chắc chắn không?"))document.querySelector(".mn1Form").submit()}</script></body>' % ''.join('<textarea name="%s">\n%s</textarea>' % (k, e(x)) for k, x in s.hc.items()))
        if p == '/Light1Category/ManageCategory':
            return ok(s.ql())
        if p == '/__trang':
            o = json.loads(body)
            k = o['Url']
            v = dict(ten=o['Name'], des=o['md'] or o['Des'], canonical=o['Canonical'], img=o['Img'], robots=o['Robots'], head=o['Script'], title=o['title'] or o['Name'])
            cu = next((x for x, t in s.trang.items() if t['id'] == o['ID']), None)
            if cu:
                t = s.trang.pop(cu)
                t.update(v)
                s.trang[k] = t
            else:
                s.moi(k, **v)
            return ok('1')
        if p.startswith('/Files/'):
            return ok('x', 'image/jpeg', 404 if p.split('/')[-1] in s.khong_anh else 200)
        k = p.strip('/')
        if k in s.chuyen:
            return route.fulfill(status=301, headers={'location': G + '/' + s.chuyen[k], 'access-control-allow-origin': '*'})
        return ok(s.html(k)) if k in s.trang else ok('404', c=404)


def chay(may, url, js, tham=None, them=()):
    """open one admin tab, load light-tools (+ them), run js (async function body) and return its value"""
    pg = CTX.new_page()
    pg.on('pageerror', lambda e: print('  [pageerror]', str(e)[:160]))
    pg.goto(G + url)
    pg.evaluate("async()=>{window.__nghi=300;(0,eval)(await (await fetch('https://raw.githubusercontent.com/x/y/%s/tools/light-tools.js')).text())}" % SHA)
    for x in them:
        pg.evaluate("async()=>{(0,eval)(await (await fetch('https://raw.githubusercontent.com/x/y/%s/tools/%s.js')).text())}" % (SHA, x))
    r = pg.evaluate('async(T)=>{%s}' % js, tham)
    pg.close()
    return r


KQ = []


def dung(ten, dk, them=''):
    KQ.append(bool(dk))
    print(('ok  ' if dk else 'SAI ') + ten + ('' if dk else '  -> ' + str(them)[:900]))


CHO = "let r;do{r=await __dangCho()}while(r.tiep);return r;"


def thu_dan(m):
    cu = {'m1': rd('modules/lap-mang-fpt-ca-mau/m1-bang-gia_copN.html'), 'm2': rd('modules/lap-mang-fpt-ca-mau/m2-an-tam_copN.html'), 'dk': rd('modules/dang-ky-online/tinh-chi-phi_copN.html')}
    old = lambda h, c: h.replace('copN', c).replace('195.000', '185.000').replace('195000', '185000').replace('230.000', '205.000')
    m.moi('thu-repo', [('cop1', '<div class="x">x</div>')])
    m.moi('lap-mang-fpt-ca-mau', [('cop11', old(cu['m1'], 'cop11')), ('cop12', old(cu['m2'], 'cop12'))], head='<script type="application/ld+json">{"a":1}</script>')
    m.moi('dang-ky-online', [('cop13', old(cu['dk'], 'cop13'))])
    f1, f2, f3 = 'modules/lap-mang-fpt-ca-mau/m1-bang-gia_copN.html', 'modules/lap-mang-fpt-ca-mau/m2-an-tam_copN.html', 'modules/dang-ky-online/tinh-chi-phi_copN.html'
    r = chay(m, '/lap-mang-fpt-ca-mau', "return await __dangNhieu([['x',['y']]],'%s')" % SHA)
    dung('dangNhieu tu choi khi khong o tab thu-repo', 'thu-repo' in r.get('err', ''), r)
    m.hong['lap-mang-fpt-ca-mau'] = ['cop12']
    r = chay(m, '/EditViewLight?url=thu-repo', "await __dangNhieu(T,'%s');" % SHA + CHO, [['lap-mang-fpt-ca-mau', [f1, f2, 'modules/khong-co_copN.html']], ['dang-ky-online', [[f3, 'cop13']]]])
    dung('dangNhieu: 3 khoi an, khoi giu ban cu duoc dan lai, file thieu bao loi rieng', r.get('khoi') == 3 and list(r.get('loi', {})) == ['lap-mang-fpt-ca-mau'] and 'khong-co' in str(r['loi']), r)
    h = m.html('lap-mang-fpt-ca-mau')
    dung('gia moi da len trang, khoi ve bang JS khong bi bao sai', '185.000' not in h and 'copN' not in h and '195000' in m.html('dang-ky-online'))
    r = chay(m, '/EditViewLight?url=lap-mang-fpt-ca-mau', "document.querySelector('.ws1LightMainFrame').contentWindow;await new Promise(z=>setTimeout(z,600));return await __dang(T,'%s')" % SHA, [f1, f2])
    dung('dang 1 trang, dan lai y het khoi cu van nhan ra', r[-1].get('allLive') is True, r)
    r = chay(m, '/EditViewLight?url=dang-ky-online', "await new Promise(z=>setTimeout(z,600));return await __dang([['%s','cop13']],'%s')" % (f3, SHA))
    dung('dan lai y het khoi ve bang JS', r[-1].get('allLive') is True and 'data-ban="' in m.html('dang-ky-online'), r)
    r = chay(m, '/EditViewLight?url=thu-repo', "return await __headNhieu(T,'%s')" % SHA, [['lap-mang-fpt-ca-mau', 'head/lap-mang-fpt-ca-mau.html']])
    dung('headNhieu ghi schema moi', r.get('xong') and rd('head/lap-mang-fpt-ca-mau.html') == m.trang['lap-mang-fpt-ca-mau']['head'], r)
    m.trang['dang-ky-online']['head'] = '<script>1</script>'


def thu_va(m):
    k = lambda c, x: '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-%s"><style>.w1-freecustom-%s .a{color:red}</style><div class="a"><p class="b">%s</p></div>' % (c, c, x)
    m.moi('thu-repo', [('cop1', '<div class="x">x</div>')])
    m.moi('trang-a', [('cop21', k('cop21', 'Hup BE6500C giá cũ')), ('cop22', k('cop22', 'cũ, cũ'))])
    va = lambda T: chay(m, '/EditViewLight?url=thu-repo', "const g=await __va(T,'%s');if(g.err)return g;let r;do{r=await __vaCho()}while(r.tiep);return r;" % SHA, T, ['va'])
    m.hong['trang-a'] = ['cop22']
    r = va([['trang-a', [['cop21', [['Hup ', ''], ['color:red', 'position:relative;color:red']]], ['cop22', [['cũ', 'mới', 1]]]]]])
    h = m.html('trang-a')
    dung('va: sua 2 khoi, khoi khong an duoc lam lai', r.get('xong') and not r.get('chuY') and 'Hup' not in h and 'position:relative;color:red' in h and 'mới, mới' in h, r)
    g0 = len(m.ghi)
    r = va([['trang-a', [['cop21', [['khong co chu nay', 'x']]]]], ['trang-a', [['cop22', [['mới', 'x']]]]]])
    dung('va: khong thay chu hoac nhieu cho thi dung, khong ghi gi', not r.get('xong') and len(m.ghi) == g0 and m.html('trang-a') == h, (r, m.ghi[g0:]))



def thu_head_chung(m):
    f = 'head/_nut-form.html'
    dau = rd('head/_phong-chu.html').strip()
    sau = "\n<!-- Google Tag Manager -->\n<script>j.src='https://www.googletagmanager.com/gtm.js?id='+i</script>\n<script>/* a && b < c */ var x='<b>&amp;</b>';</script>\n"
    m.moi('')
    m.moi('trang-a')
    m.hc = goc = {'HeadCode': dau + sau, 'BodyCode': '<b>than</b>', 'FooterCode': '', 'MetaTag': ''}
    the = rd(f).strip()
    lam = lambda js: chay(m, '/EditViewLight?url=', "window.__trangThu=['','trang-a'];" + js % SHA, them=['head-chung'])
    r = lam("return await __headChung('%s','%%s',{xem:1})" % f)
    dung('headChung xem: khong ghi gi', r.get('viec') == 'them the ftNut' and m.hc == goc and not [x for x in m.ghi if 'ClientCode' in x[0]], r)
    r = lam("return await __headChung('%s','%%s')" % f)
    dung('headChung them: dung sau khoi phong chu, phan con lai giu nguyen', r.get('xong') and m.hc == dict(goc, HeadCode=dau + '\n' + the + sau), r)
    r = lam("return await __headChung('%s','%%s')" % f)
    dung('headChung chay lai: khong ghi lai', r.get('xong') and len([x for x in m.ghi if 'ClientCode' in x[0]]) == 1, r)
    m.file[f] = '<style id="ftNut">.a{color:$1}</style>\n'
    r = lam("return await __headChung('%s','%%s')" % f)
    dung('headChung ban moi: chi thay the cu', r.get('xong') and m.hc['HeadCode'] == dau + '\n' + m.file[f].strip() + sau, r)
    giu, m.hc_hong = dict(m.hc), lambda v: v.replace(':is(', '(')
    del m.file[f]
    r = lam("return await __headChung('%s','%%s')" % f)
    dung('headChung: Light luu sai thi tu tra ban cu', not r.get('xong') and 'tra lai ban cu: duoc' in r.get('err', '') and m.hc == giu, r)
    m.hc_hong = None
    r = lam("return await __headChung('%s','%%s',{bo:1})" % f)
    dung('headChung bo: ve dung ban dau', r.get('xong') and m.hc == goc, r)
    r = lam("const L=await __headChungLui();return [L,await __headChungLui(L[1]),'%s']")
    dung('headChungLui: tra ban da chon', len(r[0]) == 4 and r[1].get('xong') and m.hc['HeadCode'] == dau + '\n' + the + sau, r)
    f2 = 'head/_ket-qua-popup.html'
    the2 = rd(f2).strip()
    r = lam("return await __headChung('%s','%%s')" % f2)
    dung('headChung the script: them ngay sau phong chu, the style va phan con lai giu nguyen', r.get('xong') and m.hc['HeadCode'] == dau + '\n' + the2 + '\n' + the + sau, r)
    m.file[f2] = the2.replace('go_so:2', 'go_so:9') + '\n'
    r = lam("return await __headChung('%s','%%s')" % f2)
    dung('headChung the script ban moi: chi thay the do', r.get('xong') and m.hc['HeadCode'] == dau + '\n' + m.file[f2].strip() + '\n' + the + sau, r)
    del m.file[f2]
    r = lam("return await __headChung('%s','%%s',{bo:1})" % f2)
    dung('headChung bo the script: the style con nguyen', r.get('xong') and m.hc['HeadCode'] == dau + '\n' + the + sau, r)


def thu_301(m):
    m.moi('thu-repo', [('cop1', '<div class="x">x</div>')])
    m.moi('trang-moi', [('cop2', '<div class="x">x</div>')])
    m.moi('trang-cu', [('cop3', '<div class="x">x</div>')])
    r = chay(m, '/EditViewLight?url=thu-repo', 'return await __r301(T);', [['/trang-cu', '/trang-moi'], ['het-han', 'trang-moi'], ['trang-x', 'khong-co'], ['trang-y', 'trang-cu']])
    dung('301: chuyen 2 trang, trang dich hong hoac dang chuyen thi khong ghi', len(r['ok']) == 2 and len(r['loi']) == 2 and m.chuyen.get('trang-cu') == 'trang-moi' and m.chuyen.get('het-han') == 'trang-moi' and 'trang-x' not in m.chuyen and 'trang-y' not in m.chuyen, (r, m.chuyen))

LPC = "let r;do{r=await __lp.cho()}while(r.tiep);return r;"


def thu_ladypage(m):
    goc = json.loads(rd('data/ladypage.json'))['trang']['goi-sky-fpt']
    fs = [k['file'] for k in goc['khoi']]
    ke = lambda n=5, slug='trang-thu': {'url': slug, 'ten': 'Trang thử', 'title': 'Trang thử tạo bằng công cụ', 'desc': 'Mô tả "trang" thử & kiểm', 'img': 'Files/224/anh.jpg', 'head': 'head/goi-sky-fpt.html', 'khoi': fs[:n]}
    dat = lambda **k: m.file.__setitem__('data/ladypage.json', json.dumps({'trang': k}))
    tao = lambda slug: chay(m, '/EditViewLight?url=thu-repo', "const g=await __lp.tao('%s','%s');if(g.err)return g;%s" % (slug, SHA, LPC), them=['lp'])
    m.moi('thu-repo', [('cop1', '<div class="x">x</div>')])
    dat(**{'trang-thu': {'id': '', 'khoi': [], 'tao': ke(4)}})
    m.khong_anh.add('anh.jpg')
    r = tao('trang-thu')
    dung('chua co anh dai dien: dung, khong ghi gi', 'chua co anh' in r.get('err', '') and not m.ghi, (r, m.ghi))
    m.moi('goi-sky-fpt', [('cop1180', '<div class="x">x</div>')])
    thu = lambda slug: chay(m, '/EditViewLight?url=thu-repo', "return await __lp.thu('%s','%s')" % (slug, SHA), them=['lp'])
    r = thu('trang-thu')
    dung('chay thu: bao thieu anh, khong ghi gi', not r.get('dat') and 'chua co anh' in ' '.join(r.get('loi', [])) and not m.ghi, (r, m.ghi))
    m.khong_anh.clear()
    r = thu('trang-thu')
    dung('chay thu: dat, khong ghi gi', r.get('dat') and r.get('dia_chi') == 'con trong' and not m.ghi and 'trang-thu' not in m.trang, (r, m.ghi))
    m.chuyen['trang-thu'] = 'thu-repo'
    r = tao('trang-thu')
    dung('dia chi dang 301: dung, khong ghi gi', '301' in r.get('err', '') and not m.ghi, (r, m.ghi))
    m.chuyen.clear()
    m.moi('bai-cu', title='Bài cũ')
    dat(**{'bai-cu': {'id': '', 'khoi': [], 'tao': ke(4, 'bai-cu')}})
    r = tao('bai-cu')
    dung('dia chi cua trang khac: dung, khong ghi gi', 'da co trang' in r.get('err', '') and not m.ghi, (r, m.ghi))
    dat(**{'trang-thu': {'id': '', 'khoi': [], 'tao': ke(4)}})
    gan0, m.hong['trang-thu'] = dict(m.gan), []
    r = tao('trang-thu')
    t = m.trang.get('trang-thu') or {}
    dung('tao trang moi', r.get('xong') and t and [k['file'] for k in r['khoi']] == fs[:4] and r['id'] == t['id'], r)
    if not r.get('xong'):
        return
    dung('trang moi: noindex, title, mo ta, schema, menu, footer', (t['robots'], t['title'], t['des'], t['head']) == ('noindex,follow', 'Trang thử tạo bằng công cụ', 'Mô tả "trang" thử & kiểm', rd('head/goi-sky-fpt.html')) and all(',landing-%s,' % t['id'] in m.gan[k] and m.gan[k].startswith(gan0[k]) for k in m.gan))
    thu = sorted(t['mods'], key=lambda x: x[3])
    dung('trang moi: dung thu tu, du code', [x[1] for x in thu] == [k['cop'] for k in r['khoi']] and all('gsk' in x[2] or 'tgoi' in x[2] for x in thu) and [x[3] for x in thu] == [5, 6, 7, 8], [x[1:2] + x[3:] for x in thu])
    dat(**{'trang-thu': {'id': r['id'], 'khoi': r['khoi'], 'tao': ke(5)}})
    n = len(m.trang)
    r2 = tao('trang-thu')
    dung('them 1 khoi vao trang da co: khong tao trang moi, giu khoi cu', r2.get('xong') and len(m.trang) == n and len(r2['khoi']) == 5 and [k['cop'] for k in r2['khoi']][:4] == [k['cop'] for k in r['khoi']], r2)
    dat(**{'trang-thu': {'id': r['id'], 'khoi': r2.get('khoi', [])}})
    sm = m.sm[811]
    r3 = chay(m, '/EditViewLight?url=thu-repo', "return await __lp.mo('trang-thu','%s')" % SHA, them=['lp'])
    dung('mo index + sitemap', r3.get('xong') and m.trang['trang-thu']['robots'] == 'index,follow' and m.sm[811] == sm + 'landing-%s,' % r['id'], r3)


def main():
    global CTX
    loc = [a for a in sys.argv[1:] if not a.startswith('-')]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None, args=['--no-sandbox'])
        for ten, fn in [(k, v) for k, v in globals().items() if k.startswith('thu_') and (not loc or k[4:] in loc)]:
            CTX = b.new_context()
            CTX.set_default_timeout(180000)
            m = May()
            CTX.route('**/*', m.xu_ly)
            print('== ' + ten[4:])
            fn(m)
            CTX.close()
        b.close()
    print('%d/%d dung' % (sum(KQ), len(KQ)))
    return 0 if all(KQ) else 1


if __name__ == '__main__':
    sys.exit(main())
