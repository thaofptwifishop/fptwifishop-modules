#!/usr/bin/env python3
# Viet / sua bai tin tuc it token. Cu phap chu gon: dau file tools/gon.py + muc "Chu gon" trong tin-tuc/QUY_TAC.md.
#   bai.py y "<tu khoa>"            trung chu de + link noi bo goi y + su that Thao da chot ve chu de do (truoc khi lap dan y)
#   bai.py hen [het]                bai nao den han so Search Console truoc/sau (21 ngay sau khi dang/sua lon); het = in ten ca bai chua toi han
#   bai.py gsc <slug|"tu khoa">     buoc 00: dia chi Search Console + JS doc bang (khong luu so lieu vao repo)
#   bai.py gsc-so <slug> < ket-qua  cum khach dang tim ma bai (nguon) con thieu trong tieu de/H2/H3
#   bai.py soat <slug> < ghi-chu    TU SOAT truoc khi dang: tu khoa, goi thieu gia, cau mo ho, anh, diem hon bai top (mau ghi chu: dau file tools/soat.py)
#   bai.py viet < bai.txt           dau bai url/title/desc/kw, dong ---, roi than bai chu gon -> nguon + build + cham (bai moi lan viet lai)
#   bai.py xem <slug> [dan-y | 10-30 | "chu"]   doc bai danh so khoi
#   bai.py sua <slug> < lenh.txt    @12= thay | @12x xoa | @12-15x | @12+ them sau | ~cu => moi | title: / desc: / kw: / img: ...   -> build + cham
#   bai.py cham <slug>              build + cham, loi kem so khoi
#   bai.py chot <slug> < ghi-chu    soat + cham + day ban nhap + in lenh Mac so voi bai top (ghi chu nhu soat, them dong 'top: <url> <url> <url>'); bo trong = dung ghi chu cu
#   bai.py chot <slug> <ma>         ma do 'bai.sh so' in ra -> kiem lai het, in lenh Light
#   bai.py xong <slug> [slug...]    (bai vua 'viet' phai chay gsc-so truoc) build + cham + commit + push, in 1 dong lenh Light + 1 dong lenh Mac
#   bai.py xong --nho <slug> [...]  sua nho bai cu chua dat chuan: chi chan LOI MOI (so voi ban goc luc nhap / commit truoc)
#   bai.py dang <slug> <id> "<viec>" <mới|sửa lớn|sửa nhỏ> ["<dong nhat ky>"]   sau khi len web: trang thai + can-index.csv + NHAT_KY + push
#   bai.py dang-nhieu "<viec>" <muc> <slug>=<id> [<slug>=<id> ...]   nhieu bai cung 1 viec, 1 lan day
#   bai.py anh < prompt.txt        nhieu anh: ngan bang dong ===; moi doan = 1 prompt; dong dau tuy chon 'khung: 16:9', 'mau: /Files/224/x.webp'; {KTV} {KD} {KH} = ky thuat vien, kinh doanh, khach nu -> in lenh Light (tin-tuc/ANH_LIGHT.md)
#   bai.py anh-mau [so|chu]        danh sach prompt mau, hoac in dung 1 mau (tin-tuc/ANH_MAU.md)
#   bai.py gop <bai giu> <bai cu> [...]          in lenh Light: xem truoc -> gop (301, sitemap, danh muc, link, bai lien quan) + noi trong repo con nhac bai cu
#   bai.py gop --ghi <bai giu> <bai cu> [...]    sau khi Light bao xong:true: doi link trong nguon/, bo khoi trang.json, ghi NHAT_KY, push
#   bai.py nhap <trang.html> [slug] lay bai cu tu file trang web vao nguon/
import csv
import datetime
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools'))
import gon  # noqa: E402
import ngay  # noqa: E402
os.chdir(R)
DS = 'tin-tuc/danh-sach.json'
REPO = 'https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/'
TAIL = '\n\nCo-Authored-By: Claude <noreply@anthropic.com>'
HEN = 21  # days before a rewritten article is compared or touched again


def run(*a):
    return subprocess.run(list(a), text=True, capture_output=True)


def ds():
    return json.load(open(DS, encoding='utf-8'))


def luu_ds(d):
    open(DS, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')


def tim(slug):
    slug = slug.strip('/')
    e = next((x for x in ds() if x['url'] == '/' + slug or x['file'] == slug + '.html'), None)
    return slug if not e else e['file'][:-5]


def nguon(slug):
    p = 'tin-tuc/nguon/%s.html' % slug
    if not os.path.exists(p) and os.path.exists('tin-tuc/bai/%s.html' % slug):
        p = 'tin-tuc/bai/%s.html' % slug
    if not os.path.exists(p):
        sys.exit('chua co %s trong repo. Bai cu tren web: Mac chay "bash bai.sh xem %s" de doc; muon sua thi bai.py nhap' % (slug, slug))
    return p


def doc(p):
    return open(p, encoding='utf-8').read()


def schema_hong(s):
    n = 0
    for x in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', s, re.S):
        try:
            json.loads(x)
        except ValueError:
            n += 1
    return n


def cham(slug):
    """build + check-bai; only problems are printed, each with its block number when known."""
    if os.path.exists('tin-tuc/nguon/%s.html' % slug):
        b = run('python3', 'tools/build-bai.py', slug)
        if b.returncode:
            print(b.stdout + b.stderr)
            return False
    c = run('node', 'tools/check-bai.js', 'tin-tuc/bai/%s.html' % slug)
    bs = [(b['n'], gon.phang(b)) for b in gon.blocks(doc(nguon(slug)))]
    L = (c.stdout + c.stderr).strip().split('\n')
    anh = [l for l in L if 'Ảnh thiếu width/height' in l]
    if len(anh) > 2:
        L = [l for l in L if l not in anh] + ['  NHẮC %d ảnh thiếu width/height' % len(anh)]
    for l in L:
        m = re.match(r'(\s{6})((?:\d+ chữ: )?)(.*)', l)
        n = next((n for n, t in bs if m.group(3).rstrip('…')[:45] in t), None) if m else None
        print('%s[%d] %s%s' % (m.group(1), n, m.group(2), m.group(3)) if n else l)
    return not c.returncode


def bai_moi(slug):
    """written with 'viet' and not published yet -> the checks before publishing are compulsory (kept in danh-sach.json, so a new chat knows too)"""
    return bool(next((x.get('nhap') for x in ds() if x['file'] == slug + '.html'), None))


def dat_meta(slug, kv):
    if 'img' in kv and not re.fullmatch(r'/Files/\S+\.(jpe?g|png|webp)', kv['img'], re.I):
        sys.exit('img: phai dang /Files/224/ten.jpg')
    d = ds()
    e = next((x for x in d if x['file'] == slug + '.html'), None)
    if not e:
        e = {'file': slug + '.html', 'title': '', 'desc': '', 'keyword': '', 'url': '/' + slug, 'status': 'Claude viết, chưa đăng'}
        d.append(e)
    for k, v in kv.items():
        e[{'kw': 'keyword'}.get(k, k)] = v
    luu_ds(d)


def viet(txt):
    dau, _, than = txt.partition('\n---\n')
    kv = dict(re.findall(r'^(url|title|desc|kw|img):\s*(.+?)\s*$', dau, re.M))
    thieu = [k for k in ('url', 'title', 'desc', 'kw') if k not in kv]
    if thieu or not than.strip():
        sys.exit('thieu %s (dau bai: url/title/desc/kw, roi dong ---)' % (', '.join(thieu) or 'than bai'))
    url = kv.pop('url').strip('/')
    if not re.fullmatch(r'[A-Za-z0-9-]+', url):
        sys.exit('slug chi gom chu khong dau, so, -')
    slug = tim(url)
    try:
        body = gon.danh_so(gon.compile_(than))
    except ValueError as e:
        sys.exit('KHONG GHI GI, sua cac dong sau (dong 1 = dong dau than bai):\n  ' + str(e).replace('\n', '\n  '))
    style = re.match(r'<style>.*?</style>', doc('tin-tuc/khung.html'), re.S).group(0)
    p = 'tin-tuc/nguon/%s.html' % slug
    print(('viet lai ' if os.path.exists(p) else 'tao ') + p)
    html = '%s\n<div class="fpt-article">\n%s\n</div>\n' % (style, body)
    open(p, 'w', encoding='utf-8').write(re.sub(r'\n{3,}', '\n\n', html))
    dat_meta(slug, dict(kv, nhap='viết %s, chưa đăng' % ngay.hom_nay()))
    cham(slug)


def goc_path(slug):
    return os.path.join(R, '.git', 'bai-goc', slug + '.html')


def giu_goc(slug, p):
    g = goc_path(slug)
    if not os.path.exists(g):
        os.makedirs(os.path.dirname(g), exist_ok=True)
        open(g, 'w', encoding='utf-8').write(doc(p))


def loi(slug):
    b = run('python3', 'tools/build-bai.py', slug)
    if b.returncode:
        return None, b.stdout + b.stderr
    c = run('node', 'tools/check-bai.js', 'tin-tuc/bai/%s.html' % slug)
    return [l.strip() for l in c.stdout.split('\n') if l.strip().startswith('LỖI')], ''


def cham_nho(slug):
    """pass if the edit adds no LỖI line that the original (nhap copy or last commit) did not already have."""
    p = 'tin-tuc/nguon/%s.html' % slug
    g = goc_path(slug)
    if os.path.exists(g):
        cu = doc(g)
    else:
        r = run('git', 'show', 'HEAD:' + p)
        if r.returncode:
            print('%s: khong co ban goc de so (chua nhap/commit) -> cham day du' % slug)
            return cham(slug)
        cu = r.stdout
    moi = doc(p)
    try:
        open(p, 'w', encoding='utf-8').write(cu)
        l_cu, e = loi(slug)
    finally:
        open(p, 'w', encoding='utf-8').write(moi)
    l_moi, e2 = loi(slug)
    if l_moi is None or l_cu is None:
        print(e or e2)
        return False
    so = lambda l: re.sub(r'\d[\d.,]*', '#', l) if re.match(r'LỖI\s+(\d[\d.,]* chữ|Tiêu đề \d|Mô tả \d|Mở bài \d)', l) else l
    cu_k = {so(l) for l in l_cu}
    them = [l for l in l_moi if so(l) not in cu_k]
    print('%s (sua nho): %d loi cu giu nguyen, %d loi moi' % (slug, len(l_moi) - len(them), len(them)))
    for l in them:
        print('  ' + l)
    return not them


def sua(slug, txt):
    kv = dict(re.findall(r'^(title|desc|kw|img):\s*(.+?)\s*$', txt, re.M))
    txt = re.sub(r'^(title|desc|kw|img):.*\n?', '', txt, flags=re.M)
    p = nguon(slug)
    if txt.strip():
        giu_goc(slug, p)
        s = doc(p)
        if p.startswith('tin-tuc/bai/'):
            s = re.sub(r'\n<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>', '', s, flags=re.S)
            p = 'tin-tuc/nguon/%s.html' % slug
        try:
            moi, log = gon.patch(s, txt)
        except ValueError as e:
            sys.exit('KHONG SUA GI: %s' % e)
        if schema_hong(moi) > schema_hong(s):
            sys.exit('KHONG SUA GI: schema JSON se hong (dau " trong chu moi?)')
        open(p, 'w', encoding='utf-8').write(moi)
        print('\n'.join(log))
        if '"FAQPage"' in moi and any(l.startswith(('sua', 'xoa', 'them')) for l in log):
            print('NHAC: bai co schema FAQ go tay; sua cau hoi/tra loi thi dung ~cu => moi de schema doi theo')
    if kv:
        dat_meta(slug, kv)
        print('doi ' + ', '.join(kv))
    cham(slug)


def day(msg, chi=None):
    f = [chi] if chi else ['tin-tuc', 'data/trang.json', 'data/chung.json', 'data/tu-da-chot.json', 'data/tim-kiem.json']
    if not chi:
        import tim_kiem
        tim_kiem.ghi()
    run('git', 'add', *f)
    if run('git', 'diff', '--cached', '--quiet', '--', *f).returncode:
        run('git', 'commit', '-qm', msg + TAIL, *(['--', chi] if chi else []))
    for _ in range(2):
        p = run('git', '-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD:main')
        if not p.returncode:
            return run('git', 'rev-parse', 'HEAD').stdout.strip()
        run('git', 'fetch', '-q', '--depth=50', 'origin', 'main')
        if run('git', 'rebase', '-q', '--autostash', 'origin/main').returncode:
            run('git', 'rebase', '--abort')
            break
    sys.exit('push loi: ' + p.stderr)


def xong(slugs, du=False):
    """du: every gate applies, also to an article that is already online"""
    nho = '--nho' in slugs
    slugs = [tim(s) for s in slugs if s != '--nho']
    import soat as st
    for s in slugs:
        if du or bai_moi(s):
            if not os.path.exists(st.f(s)):
                sys.exit('%s: CHUA TU SOAT, chua day gi len -> bai.py soat %s <<E (mau ghi chu: dau file tools/soat.py)' % (s, s))
            if not st.soat(s):
                sys.exit(1)
    if not all([(cham_nho if nho else cham)(s) for s in slugs]):
        sys.exit('con LOI -> sua roi chay lai')
    sha = day('tin tuc: ' + ', '.join(slugs))
    thieu = [] if nho else [s for s in slugs if (du or bai_moi(s)) and not st.da_so(s)]
    if thieu:
        print('DA DAY BAN NHAP, CHUA DUOC DAN: so ban cuoi voi bai top truoc.')
        for s in thieu:
            top = ' '.join("'%s'" % u for u in st.top(s)) or '<3-4 url top>'
            print('  MAC: cd "$HOME/mnt/viet bai tin tuc" && SHA=%s bash bai.sh so %s %s' % (sha, s, top))
            print('  Con y dang co -> bai.py sua, roi bai.py chot %s </dev/null. Du roi -> python3 tools/bai.py chot %s <MA o cuoi ket qua>' % (s, s))
        sys.exit(1)
    print('LIGHT (tab /Light1Product/ManageProduct?type=blog&categoryID=0&take=100&nameSort=createDateDESC), moi bai 1 lenh, tra ve {xong:true} la xong (tu tao/dan/kiem/gan, anh dai dien neu co img:, bai moi tu vao sitemap):')
    for s in slugs:
        print("eval(await (await fetch('%s%s/tools/light-tools.js')).text()); await __baiDang('%s','%s')" % (REPO, sha, s, sha))
    luu = [s for s in slugs if nho or not st.da_so(s)]  # 'bai.sh so' already saved the compared draft on the Mac
    if luu:
        print('MAC: cd "$HOME/mnt/viet bai tin tuc" && bash bai.sh luu %s %s' % (sha, ' '.join(luu)))


def dang(bai, viec, muc, so_tay=''):
    """bai = [(slug, id on Light)]; several articles with the same small change = 1 commit"""
    if muc not in ('mới', 'sửa lớn', 'sửa nhỏ'):
        sys.exit('muc: mới | sửa lớn | sửa nhỏ')
    d, hom, dong = ds(), datetime.datetime.now(ngay.VN).strftime('%d/%m/%Y'), []
    for slug, id_ in bai:
        e = next((x for x in d if x['file'] == slug + '.html'), None) or sys.exit('khong co ' + slug)
        e['status'] = 'Đã đăng %s (id %s). %s' % (hom, id_, viec)
        e.pop('nhap', None)
        dong.append([hom, e['url'], viec, muc, ''])
    luu_ds(d)
    p = 'tin-tuc/can-index.csv'
    if not doc(p).endswith('\n'):
        open(p, 'a', encoding='utf-8').write('\n')
    with open(p, 'a', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(dong)
    if so_tay:
        n = doc('tin-tuc/NHAT_KY.md').rstrip('\n')
        open('tin-tuc/NHAT_KY.md', 'w', encoding='utf-8').write('%s\n- %s %s\n' % (n, hom[:5], so_tay.strip()))
    day('dang: ' + (bai[0][0] if len(bai) == 1 else '%d bai, %s' % (len(bai), viec)))
    for slug, _ in bai:
        if os.path.exists(goc_path(slug)):
            os.remove(goc_path(slug))
    print('SHEET index (them %d dong): ' % len(dong) + json.dumps(dong, ensure_ascii=False))


GH = "for(const f of ['light-tools','doi-chu','gop-bai'])(0,eval)(await (await fetch('%s%s/tools/'+f+'.js')).text()); "


def gop(a):
    ghi = '--ghi' in a
    a = [x.strip('/').replace('https://fptwifishop.vn/', '') for x in a if x != '--ghi']
    if len(a) < 2 or len(set(a)) != len(a) or not all(re.fullmatch(r'[A-Za-z0-9-]+', x) for x in a):
        sys.exit('bai.py gop [--ghi] <bai giu> <bai cu> [bai cu...]  (slug, khong trung nhau)')
    giu, cu = a[0], a[1:]
    import soat as st
    dich = not os.path.exists('tin-tuc/nguon/%s.html' % tim(giu))  # trang dich (landing): khong co nguon de soat
    chua = [] if dich else [x for x in cu if x not in st.da_gop(tim(giu))]
    if dich and not ghi:
        print('BAI GIU LA TRANG DICH: tu xem gsc_bai(days=365) cua bai cu da co cho tren trang dich chua')
    if not ghi and chua:
        sys.exit('CHUA GOP: xem gsc_bai(days=365, limit=200) cua tung bai cu, dua cum dang giu vao bai.py soat %s, kem dong:\n%s' % (giu, '\n'.join('gop: /' + x for x in chua)))
    tim_ = re.compile(r'(?<=/)(%s)(?=["\'#?)\s/]|$)' % '|'.join(map(re.escape, sorted(cu, key=len, reverse=True))), re.M)
    if not ghi:
        sha = run('git', 'rev-parse', 'origin/main').stdout.strip()
        print('LIGHT (tab ManageProduct?type=blog). 1) xem truoc, KHONG ghi:')
        print(GH % (REPO, sha) + 'await __gop.thu(%s,%s)' % (json.dumps(giu), json.dumps(cu)))
        print('2) dung y thi: await __gop.chay()   (tra ve {dang:...} thi await __gop.cho())')
        print('3) xong:true -> python3 tools/bai.py gop --ghi ' + ' '.join(a))
        ds_ = [f for f in run('git', 'grep', '-lE', '/(%s)(["\'#?)/ ]|$)' % '|'.join(cu)).stdout.split()
               if not re.search(r'NHAT_KY|TOM_TAT|KE_HOACH|CONG_CU|can-index|tu-da-chot|^backup/|^tin-tuc/(nguon|bai|danh-sach|trang-con)|^data/trang.json', f)]
        if ds_:
            print('File khac trong repo con nhac bai cu, SUA TAY: ' + ', '.join(ds_))
        return
    doi = []
    for d in ('nguon', 'bai'):
        for f in sorted(os.listdir('tin-tuc/' + d)):
            p = 'tin-tuc/%s/%s' % (d, f)
            if not f.endswith('.html') or f[:-5] in cu:
                continue
            t = doc(p)
            m = re.sub(r'((?:href\s*=\s*["\']|"(?:url|item|@id)"\s*:\s*")(?:https?://(?:www\.)?fptwifishop\.vn)?/)(%s)/?(?=["\'#?])' % '|'.join(map(re.escape, sorted(cu, key=len, reverse=True))), lambda k: k.group(1) + giu, t)
            if m != t:
                open(p, 'w', encoding='utf-8').write(m)
                doi.append(p)
    p = 'data/trang.json'
    t = json.load(open(p, encoding='utf-8'))
    con = [x for x in t if x['url'].strip('/') not in cu]
    bo = len(t) - len(con)
    if bo:
        open(p, 'w', encoding='utf-8').write(json.dumps(con, ensure_ascii=False, indent=1) + '\n')
    luu_ds([x for x in ds() if x['url'].strip('/') not in cu])
    for x in cu:
        for d in ('nguon', 'bai'):
            if os.path.exists('tin-tuc/%s/%s.html' % (d, x)):
                os.remove('tin-tuc/%s/%s.html' % (d, x))
    p = 'tin-tuc/trang-con-box-f1.md'
    t = doc(p)
    m = ''.join(l for l in t.splitlines(True) if not (l.startswith('- /') and tim_.search(l)))
    if m != t:
        open(p, 'w', encoding='utf-8').write(m)
    hom = datetime.datetime.now(ngay.VN)
    nk = doc('tin-tuc/NHAT_KY.md')
    dong = '- ✅ %s Gộp 301 bằng `__gop`: %s → /%s. Bản cũ (localStorage): `__gopBak_<slug>`, `__soBak_<id>`, `__smBak_<811|863>_%s_<id bài giữ>`.\n' % (
        hom.strftime('%d/%m'), ', '.join('/' + x for x in cu), giu, hom.strftime('%Y-%m-%d'))
    k = nk.find('\n# Mục đề tài')
    nk = nk.rstrip('\n') + '\n' + dong if k < 0 else nk[:k].rstrip('\n') + '\n' + dong + nk[k:]
    open('tin-tuc/NHAT_KY.md', 'w', encoding='utf-8').write(nk)
    sha = day('gop 301 ve /%s: %s' % (giu, ', '.join(cu)))
    print('doi link: %s | bo %d dong trang.json | NHAT_KY da ghi | %s' % (', '.join(doi) or 'khong co', bo, sha[:7]))


def anh_mau(x=''):
    p = re.split(r'^### ', doc('tin-tuc/ANH_MAU.md'), flags=re.M)[1:]
    if not x:
        for i, m in enumerate(p, 1):
            h = re.search(r'Hợp với: ([^·\n]+)', m)
            print('%d. %s%s' % (i, m.split('\n')[0], ' — ' + h.group(1).strip() if h else ''))
        return
    c = [p[int(x) - 1]] if x.isdigit() and 0 < int(x) <= len(p) else [m for m in p if x.lower() in m.split('\n')[0].lower()]
    print('\n'.join('### ' + m.strip() for m in c[:2]) or 'khong co mau "%s"' % x)


def anh1(txt):
    khung, mau, l = '3:2', [], []
    for x in (y.strip() for y in txt.strip().split('\n')):
        m = re.match(r'(khung|mau):\s*(\S+)$', x)
        if m and m.group(1) == 'khung':
            khung = m.group(2)
        elif m:
            mau.append(m.group(2))
        elif x:
            l.append(x)
    p = ' '.join(l)
    md = open('tin-tuc/ANH_LIGHT.md', encoding='utf-8').read()
    for k, w in (('KTV', 'kỹ thuật viên'), ('KD', 'nhân viên (kinh doanh|tư vấn)')):
        if re.search(w, p, re.I) and '{%s}' % k not in p:
            sys.exit('co %s ma thieu {%s} (trang phuc)' % (w, k))
    for k in ('KTV', 'KD', 'KH'):
        m = re.search(r'^## \{%s\}.*\n(.+)$' % k, md, re.M)
        p = p.replace('{%s}' % k, m.group(1))
    if len(p) < 120:
        sys.exit('prompt qua ngan, Light se tu bia. Mau: bai.py anh-mau')
    if re.search(r'\d{2,3}[.,]\d{3}\s*đ|giảm\s*\d+\s*%', p, re.I):
        sys.exit('khong dua gia / khuyen mai vao anh (gia doi thi anh sai)')
    if not re.search(r'chỉ có đúng|không (có |thêm )?chữ', p, re.I):
        sys.exit('ghi ro: "Khong chu trong anh" hoac "Chi co dung N dong chu: ..."')
    o = {'khung': khung}
    if mau:
        o['mau'] = mau
    return {'mota': p, 'exp': o}


def anh(txt):
    doan = [x for x in re.split(r'^===+\s*$', txt, flags=re.M) if x.strip()]
    if not 1 <= len(doan) <= 6:
        sys.exit('1-6 anh moi lan, ngan nhau bang dong ===')
    l = []
    for i, x in enumerate(doan, 1):
        try:
            l.append(anh1(x))
        except SystemExit as e:
            sys.exit('ANH %d: %s' % (i, e))
    p = 'tin-tuc/anh-cho.json'
    open(p, 'w', encoding='utf-8').write(json.dumps(l, ensure_ascii=False, indent=1) + '\n')
    sha = day('anh cho ve: %d' % len(l), p)
    print('LIGHT (tab ManageProduct?type=blog), %d anh:' % len(l))
    print("eval(await (await fetch('%s%s/tools/light-tools.js')).text()); await __anhNhieu('%s')" % (REPO, sha, sha))
    print('Roi: await __anhCho()   (lap den khi het:true, KHONG tai lai trang) -> xem tung anh, soat dau -> bai.py sua: @n+ ![alt](src WxH)')
    if len(l) > 1:
        print("Ve lai rieng anh 2: sua prompt, chay lai bai.py anh chi voi anh do")


def lich():
    """{url: (date of the last new/big edit, what)} from can-index.csv"""
    ra = {}
    for x in csv.DictReader(open('tin-tuc/can-index.csv', encoding='utf-8')):
        if x['muc'] in ('mới', 'sửa lớn'):
            n = datetime.datetime.strptime(x['ngay'], '%d/%m/%Y').date()
            if x['url'] not in ra or n >= ra[x['url']][0]:
                ra[x['url']] = (n, x['viec'])
    return ra


def hen(het=False):
    hom = datetime.datetime.now(ngay.VN).date()
    con = {e['url'] for e in json.load(open('data/trang.json', encoding='utf-8'))} | {x['url'] for x in ds()}
    moc = {}
    for u, (n, _) in lich().items():
        if u in con:
            moc.setdefault(n, []).append(u.strip('/'))
    for n in sorted(moc):
        den = n + datetime.timedelta(days=HEN)
        if den > hom:
            print('%s: con %d ngay — %s' % (den.strftime('%d/%m'), (den - hom).days, ', '.join(sorted(moc[n])) if het or (den - hom).days <= 7 else '%d bai (hen het = in ten)' % len(moc[n])))
        elif (hom - den).days <= 30:
            print('DEN HAN  gsc_so_sanh(urls=%s, ngay_moc="%s")' % (json.dumps(sorted(moc[n])), n.isoformat()))


def su_that(q):
    """facts of data/chung.json about this topic, so nobody asks Thao again or writes against them"""
    import trang as T
    w = [x for x in T.norm(q).split() if x not in T.CHUNG and x not in T.DONG_TU and len(x) > 1]
    cap = [' '.join(p) for p in zip(w, w[1:])]
    ra = []
    for k, v in json.load(open('data/chung.json', encoding='utf-8')).items():
        if k.startswith('_') or k in ('sai', 'soi_bo_qua'):
            continue
        for k2, x in (v.items() if isinstance(v, dict) else enumerate(v) if isinstance(v, list) else [('', v)]):
            chu = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
            t, kh = T.norm(chu), ' %s ' % T.fold('%s %s' % (k, k2))
            n = sum(3 * (' %s ' % T.fold(y) in kh) + (' %s ' % y in t) for y in w) + 2 * sum(' %s ' % y in t for y in cap)
            if n > 1 and not str(k2).startswith('_'):
                ra.append((n, k + ('.%s' % k2 if isinstance(v, dict) else ''), chu))
    ra.sort(key=lambda x: -x[0])
    return ['%s: %s' % (k, re.sub(r'^Thao \d+/\d+(/\d+)?: ', '', t)[:330]) for n, k, t in ra[:7] if n * 3 >= ra[0][0]]


def y(q):
    k = [l for l in run('python3', 'tools/trang.py', 'kiem', q).stdout.split('\n') if l.strip()]
    hom, L = datetime.datetime.now(ngay.VN).date(), lich()
    cu = doc('tin-tuc/trang-con-box-f1.md')
    print('TRUNG CHU DE (>=75% thi bao Thao truoc):')
    for l in k[:6]:
        u = next((x for x in l.split() if x.startswith('/')), '')
        n = L.get(u)
        g = ' [sua lon %s, dung dong toi %s]' % (n[0].strftime('%d/%m'), (n[0] + datetime.timedelta(days=HEN)).strftime('%d/%m')) if n and (hom - n[0]).days < HEN else ''
        print(l + g + (' [con thong tin cu ve box/F1, xem trang-con-box-f1.md]' if u and '- %s\n' % u in cu else ''))
    l = [x for x in run('python3', 'tools/trang.py', 'lien-ket', q).stdout.split('\n') if x.strip() and not any(x.split()[2:3] == z.split()[2:3] for z in k[:1])]
    print('LINK GOI Y:\n' + '\n'.join(l[:8]))
    f = su_that(q)
    print('SU THAT DA CHOT (data/chung.json, viet theo, dung hoi lai):\n' + ('\n'.join('- ' + x for x in f) or '- chua co gi ve chu de nay -> hoi Thao'))


def main(a):
    c, n = (a[0] if a else ''), len(a)
    if c == 'y' and n == 2:
        y(a[1])
    elif c == 'hen' and n <= 2:
        hen(n == 2)
    elif c in ('gsc', 'gsc-so') and n == 2:
        sys.stdout.flush()
        x = a[1] if c == 'gsc' else tim(a[1])
        r = subprocess.run(['python3', 'tools/gsc.py', 'link' if c == 'gsc' else 'so', x]).returncode
        sys.exit(r)
    elif c == 'soat' and n == 2:
        import soat as st
        sys.exit(0 if st.soat(tim(a[1]), '' if sys.stdin.isatty() else sys.stdin.read()) else 1)
    elif c == 'viet' and n == 1:
        viet(sys.stdin.read())
    elif c == 'xem' and n in (2, 3):
        print(gon.show(doc(nguon(tim(a[1]))), a[2] if n == 3 else ''))
    elif c == 'sua' and n == 2:
        sua(tim(a[1]), sys.stdin.read())
    elif c == 'cham' and n == 2:
        sys.exit(0 if cham(tim(a[1])) else 1)
    elif c == 'xong' and n >= 2:
        xong(a[1:])
    elif c == 'chot' and n in (2, 3):
        import soat as st
        s = tim(a[1])
        if n == 3 and not re.fullmatch('[0-9a-f]{8}', a[2]):
            sys.exit('ma la 8 ky tu "bai.sh so" in o dong cuoi')
        txt = 'so: ' + a[2] if n == 3 else '' if sys.stdin.isatty() else sys.stdin.read()
        if not os.path.exists(st.f(s)) and not txt.strip():
            sys.exit('chua co ghi chu -> bai.py chot %s <<E (mau: dau file tools/soat.py)' % s)
        if txt.strip():
            st.ghi(s, txt)
        xong([s], True)
    elif c == 'dang' and n in (5, 6):
        dang([(tim(a[1]), a[2])], a[3], a[4], *a[5:])
    elif c == 'dang-nhieu' and n >= 4 and all('=' in x for x in a[3:]):
        dang([(tim(x.split('=')[0]), x.split('=')[1]) for x in a[3:]], a[1], a[2])
    elif c == 'anh' and n == 1:
        anh(sys.stdin.read())
    elif c == 'anh-mau' and n in (1, 2):
        anh_mau(*a[1:])
    elif c == 'gop' and n >= 3:
        gop(a[1:])
    elif c == 'nhap' and n in (2, 3):
        print(run('python3', 'tools/lay-bai.py', *a[1:]).stdout)
    else:
        sys.exit(doc(__file__).split('\nimport')[0])


if __name__ == '__main__':
    main(sys.argv[1:])
