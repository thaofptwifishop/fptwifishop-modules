#!/usr/bin/env python3
# Landing pages (ladypage) from compact text. Syntax + whole procedure: LADYPAGE.md. Source: ladypage/<slug>.txt (edit it directly, then "dung").
#   lp.py ds                     every landing page: id on Light, blocks, robots, open points
#   lp.py y "<tu khoa>"          same topic already covered?, links, facts already settled (before writing)
#   lp.py mau [slug]             text of a live page to copy from (default goi-sky-fpt)
#   lp.py viet < trang.txt       new page: save, build, check
#   lp.py dung <slug>            build + check after editing ladypage/<slug>.txt
#   lp.py xem <slug> [--anh <folder>]   pictures (phone + computer) + layout checks (tools/xem-thu.py)
#   lp.py xong <slug>            build + all checks + commit + push -> prints the Light command (create the page, or paste only the blocks that changed)
#   lp.py ghi <slug> '<json>'    save what Light returned (id, blocks) -> data/ladypage.json, data/trang.json, push
#   lp.py mo <slug>              command that makes the page public (index, sitemap)
#   lp.py sinh                   rebuild all pages (price sync calls it)
import glob
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools'))
os.chdir(R)
import lp_khoi as K  # noqa: E402
import ngay  # noqa: E402

SO = 'data/ladypage.json'
REPO = 'https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/'
TAIL = '\n\nCo-Authored-By: Claude <noreply@anthropic.com>'
f_ = lambda slug: 'ladypage/%s.txt' % slug
doc = lambda p: open(p, encoding='utf-8').read()


def run(*a):
    return subprocess.run(list(a), text=True, capture_output=True)


def so():
    return json.load(open(SO, encoding='utf-8'))


def luu_so(d):
    """one line per block, so a change shows up as one line in git"""
    o = []
    for s, t in sorted(d['trang'].items()):
        k = {a: b for a, b in t.items() if a != 'khoi'}
        o.append('  %s: %s,\n   "khoi": [\n%s\n   ]}' % (json.dumps(s), json.dumps(k, ensure_ascii=False)[:-1], ',\n'.join('    ' + json.dumps(x, ensure_ascii=False) for x in t.get('khoi', []))))
    s = '{\n "_doc": %s,\n "trang": {\n%s\n }\n}\n' % (json.dumps(d['_doc'], ensure_ascii=False), ',\n'.join(o))
    json.loads(s)
    open(SO, 'w', encoding='utf-8').write(s)


def dung(slug, im=False):
    """build one page; returns the Trang object"""
    if not os.path.exists(f_(slug)):
        sys.exit('chua co %s (lp.py viet < trang.txt)' % f_(slug))
    try:
        T = K.Trang(doc(f_(slug)))
        if T.slug != slug:
            sys.exit('url: %s khac ten file %s' % (T.slug, slug))
        T.dung()
    except (K.Loi, ValueError, KeyError) as e:
        sys.exit('%s: KHONG SINH TRANG, sua cac dong sau:\n  %s' % (f_(slug), str(e).replace('\n', '\n  ')))
    if not im:
        print('modules/%s/: %s | head/%s.html' % (slug, ', '.join(T.ra), slug))
    return T


CAU = re.compile(r'(?<=[.!?])\s+(?=[A-ZĐÀ-Ỹ0-9"“(])')
QUANG_CAO = re.compile(r'bên thứ (?:3|ba)|lắp đặt|triển khai|tận nơi', re.I)


def soat(T):
    """content checks -> (errors, reminders)"""
    import trang as TR
    loi, nhac = [], []
    m, kw = T.K, T.K['kw'].lower()
    n = len(m['title'])
    if not 50 <= n <= 60:
        (nhac if 45 <= n <= 63 else loi).append('title %d ky tu (nen 50-60)' % n)
    if kw not in m['title'].lower():
        loi.append('title thieu tu khoa "%s"' % m['kw'])
    n = len(T.desc)
    if not 140 <= n <= 160:
        loi.append('desc %d ky tu (can 140-160)' % n)
    if kw not in T.desc.lower():
        nhac.append('desc thieu tu khoa')
    tho = {k: re.sub(r'<(style|script)\b.*?</\1>', '', h, flags=re.S) for k, h in T.ra.items()}
    chu = lambda h: re.sub(r'\s+', ' ', K.html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
    dau = [chu(x) for h in tho.values() for x in re.findall(r'<h[123]\b[^>]*>(.*?)</h[123]>', h, re.S)]
    if kw not in dau[0].lower():
        loi.append('H1 thieu tu khoa')
    if sum(kw in x.lower() for x in dau[1:]) < 1:
        nhac.append('chua H2/H3 nao co tu khoa')
    hang = ' '.join(l for _, _, L in T.K['khoi'] for _, l in L)
    go = [x for x in re.findall(r'(?<![\d.:])\d{2,3}(?:\.000)+\s?đ|\b\d{2,3}[kK]\b', re.sub(r'\{[^}]*\}', '', hang)) if x.replace(' ', '') not in (K.d(K.PHI), K.d(K.C['phi_hoa_mang_wifi7']), K.d(K.C['phi_hoa_mang_doanh_nghiep']))]
    if go:
        loi.append('gia go tay: %s -> {MIN:MA} {MAX:MA} {GIA:MA@tinh} {PHI} {BOX}' % ', '.join(dict.fromkeys(go)))
    if re.search(r'30\s?%|FTEL30', hang):
        loi.append('khuyen mai go tay (30%): dung dong {KM}, tu an khi het dot')
    lk = [u for h in tho.values() for u in re.findall(r'href="(/[^"#?]*)', h)]
    co = {e['url']: e for e in TR.load()}
    sai = sorted({u for u in lk if u not in co and u != '/' + T.slug and u not in ('/thank-you', '/')})
    if sai:
        nhac.append('link khong co trong data/trang.json: ' + ', '.join(sai))
    an = sorted({u for u in lk if 'noindex' in (co.get(u, {}).get('robots') or '') and u not in ('/dang-ky-online', '/thank-you')})
    if an:
        nhac.append('link toi trang noindex: ' + ', '.join(an))
    if len(set(lk) - {'/thank-you', '/dang-ky-online'}) < 3:
        nhac.append('moi co %d link noi bo toi trang khac (nen >= 3: lp.py y)' % len(set(lk) - {'/thank-you', '/dang-ky-online'}))
    dai = [c for h in tho.values() for p in re.findall(r'<(?:p|li|td)\b[^>]*>(.*?)</(?:p|li|td)>', h, re.S) for c in CAU.split(chu(p)) if len(c.split()) > 25]
    if dai:
        nhac.append('%d cau qua 25 chu: %s' % (len(dai), ' | '.join(c[:70] for c in dai[:4])))
    lon = [(q, len(a.split())) for q, a in T.faq if not 12 <= len(a.split()) <= 60]
    if lon:
        nhac.append('hoi dap nen 12-60 chu: ' + '; '.join('%s (%d)' % (q[:50], k) for q, k in lon))
    if not T.faq:
        nhac.append('trang khong co khoi hoi-dap')
    if m.get('ads'):
        x = sorted({y.lower() for h in tho.values() for y in QUANG_CAO.findall(chu(h))})
        if x:
            loi.append('trang chay quang cao: bo chu "%s" (chinh sach Google Ads)' % '", "'.join(x))
    r = run('node', 'tools/check-chung.js', 'modules/' + T.slug, 'head/%s.html' % T.slug)
    loi += [l.strip()[:220] for l in r.stdout.split('\n') if re.search(r'LECH|LỆCH|Lệch', l)]
    r = run('node', 'tools/lint.js', 'modules/' + T.slug, 'head/%s.html' % T.slug)
    loi += [l[6:] for l in r.stdout.split('\n') if l.startswith('ERROR')]
    trung = [(sc, e) for sc, e in TR.diem(m['kw'], TR.load()) if sc >= .75 and e['loai'] != 'khac' and e['url'] != '/' + T.slug]
    if trung:
        nhac.append('trang cung chu de: ' + ', '.join('%s (%d%%)' % (e['url'], sc * 100) for sc, e in sorted(trung, key=lambda x: -x[0])[:5]))
    lap = giong(T.slug)
    if lap:
        nhac.append('doan giong trang khac: ' + '; '.join(lap[:4]))
    return loi, nhac


def giong(slug):
    """sentences also standing word for word in another ladypage source"""
    cau = lambda s: {re.sub(r'\W+', ' ', x).lower().strip(): x for x in CAU.split(re.sub(r'\n', '. ', s.partition('\n---\n')[2])) if len(x.split()) >= 14}
    minh, ra = cau(doc(f_(slug))), []
    for p in sorted(glob.glob('ladypage/*.txt')):
        if p != f_(slug):
            k = cau(doc(p))
            ra += ['%s: "%s"' % (os.path.basename(p)[:-4], minh[x][:60]) for x in minh if x in k]
    return ra


def cham(T):
    loi, nhac = soat(T)
    for x in loi:
        print('  LOI  ' + x)
    for x in nhac:
        print('  NHAC ' + x)
    print('=> %s' % ('CHUA DAT' if loi else 'NOI DUNG DAT -> lp.py xem ' + T.slug))
    return not loi


def viet(txt):
    m = re.search(r'^url:\s*/?([a-z0-9-]+)\s*$', txt, re.M)
    if not m:
        sys.exit('thieu dong url: /slug (chu khong dau, so, -)')
    slug = m.group(1)
    try:
        K.doc(txt)
    except ValueError as e:
        sys.exit('KHONG GHI GI, sua cac dong sau:\n  ' + str(e).replace('\n', '\n  '))
    if os.path.exists(f_(slug)):
        print('ghi de ' + f_(slug))
    open(f_(slug), 'w', encoding='utf-8').write(txt.strip('\n') + '\n')
    cham(dung(slug))


def xem(slug, a=()):
    import importlib
    X = importlib.import_module('xem-thu')
    fs = ['modules/%s/%s_copN.html' % (slug, k) for k in dung(slug, True).ra] if os.path.exists(f_(slug)) else X.cac_khoi(slug)
    anh = a[a.index('--anh') + 1] if '--anh' in a else None
    kq, hinh = X.kiem(slug, fs, anh, ra='/tmp/xem-' + slug)
    n = X.in_ra(kq)
    print('HINH: ' + '  '.join(hinh))
    return n


def day(files, msg):
    if 'data/trang.json' in files:
        import tim_kiem
        tim_kiem.ghi()
        files = [*files, 'data/tim-kiem.json']
    run('git', 'add', '-A', '--', *files)
    if run('git', 'diff', '--cached', '--quiet').returncode:
        run('git', 'commit', '-qm', msg + TAIL)
    for _ in range(2):
        p = run('git', '-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD:main')
        if not p.returncode:
            return run('git', 'rev-parse', 'HEAD').stdout.strip()
        run('git', 'fetch', '-q', '--depth=50', 'origin', 'main')
        if run('git', 'rebase', '-q', '--autostash', 'origin/main').returncode:
            run('git', 'rebase', '--abort')
            break
    sys.exit('push loi: ' + p.stderr)


NAP = "for(const f of ['light-tools','lp'])(0,eval)(await (await fetch('%s%s/tools/'+f+'.js')).text()); "


def ban_kep(T):
    """what the browser needs to create the page"""
    return {'url': T.slug, 'ten': T.K.get('dich-vu') or T.K['kw'][0].upper() + T.K['kw'][1:], 'title': T.K['title'], 'desc': T.desc, 'img': T.anh[0].lstrip('/'), 'head': 'head/%s.html' % T.slug,
            'khoi': ['modules/%s/%s_copN.html' % (T.slug, k) for k in T.ra]}


def doi_ten(slug, t, T):
    if t.get('tieu_de') not in (None, [T.K['title'], T.desc]):
        print('DOI TITLE/MO TA (sau khi nap tools/seo/trang.js): await __trang.sua([%s])' % json.dumps({'slug': slug, 'title': T.K['title'], 'des': T.desc}, ensure_ascii=False))


def xong(slug):
    T = dung(slug)
    if not cham(T) or xem(slug):
        sys.exit('con LOI -> sua ladypage/%s.txt roi chay lai' % slug)
    d = so()
    t = d['trang'].setdefault(slug, {'id': '', 'robots': 'chua tao', 'khoi': []})
    fs = ['modules/%s/%s_copN.html' % (slug, k) for k in T.ra]
    co = {k['file']: k for k in t['khoi']}
    moi = not t['id']
    them = [f for f in fs if f not in co]
    if moi or them or len(co) != len(fs):
        t['tao'] = ban_kep(T)
    ra = {f for f in fs if moi or f not in co or ngay.loai(run('git', 'show', 'HEAD:' + f).stdout, doc(f)) or f in t.get('cho_dan', [])}
    hd = 'head/%s.html' % slug
    dau = ngay.loai(run('git', 'show', 'HEAD:' + hd).stdout, doc(hd)) == 'chu' or hd in t.get('cho_dan', [])
    if not moi:
        t['cho_dan'] = sorted(ra) + ([hd] if dau else [])
        if not t['cho_dan']:
            t.pop('cho_dan')
    luu_so(d)
    sha = day(['ladypage', 'modules/' + slug, 'head', SO, 'data/chung.json', 'data/trang.json'], ('ladypage moi: ' if moi else 'ladypage: ') + slug)
    if moi:
        x = (json.dumps(slug), json.dumps(sha))
        print('LIGHT (tab EditViewLight?url=thu-repo) TAO TRANG, de noindex:\n  %sawait __lp.thu(%s,%s)   <- thu, khong ghi gi; dat:true moi lam tiep\n  await __lp.tao(%s,%s)\n  roi lap: await __lp.cho()  toi khi xong:true -> python3 tools/lp.py ghi %s \'<json tra ve>\'' % (NAP % (REPO, sha), *x, *x, slug))
        return
    if them or len(co) != len(fs):
        print('THEM/BOT KHOI: %s -> LIGHT:\n  %sawait __lp.tao(%s,%s)   (trang da co: chi them khoi thieu, sap lai thu tu, dan khoi doi)' % (', '.join(them) or 'bot khoi', NAP % (REPO, sha), json.dumps(slug), json.dumps(sha)))
        if dau:
            print('XONG KHOI thi dan SCHEMA HEAD: await __headNhieu(%s,%s)' % (json.dumps([[slug, hd]]), json.dumps(sha)))
        doi_ten(slug, t, T)
        return
    import importlib
    DB = importlib.import_module('dong-bo-trang')
    if not ra and not dau:
        print('KHONG CO GI DOI, khong can dan.')
        return
    DB.lenh([[slug, [[f, co[f]['cop']] for f in fs if f in ra]]] if ra else [], [[slug, hd]] if dau else [], sha)
    doi_ten(slug, t, T)
    print('Dan xong: python3 tools/lp.py ghi %s ok' % slug)


def ghi(slug, x):
    d = so()
    t = d['trang'].get(slug) or sys.exit('khong co %s trong %s' % (slug, SO))
    if x != 'ok':
        r = json.loads(x)
        if not r.get('id') or not r.get('khoi'):
            sys.exit('can {id, khoi:[{file,cop,id,vi_tri}]}')
        t.update(id=str(r['id']), khoi=sorted(r['khoi'], key=lambda k: k['vi_tri']), robots=r.get('robots') or t['robots'])
        t.setdefault('ngay', ngay.hom_nay())
        t['con'] = ['xin lập chỉ mục'] if t['robots'].startswith('index') else ['Thao xem trang + gửi thử form', 'mở index: lp.py mo ' + slug]
    t.pop('cho_dan', None)
    t.pop('tao', None)
    if os.path.exists(f_(slug)):
        T = K.Trang(doc(f_(slug)), ghi=False)
        T.dung()
        t['tieu_de'], T = [T.K['title'], T.desc], T.K
        import trang as TR
        L = TR.goc()
        e = next((e for e in L if e['url'] == '/' + slug), None)
        if not e:
            e = {'url': '/' + slug, 'loai': 'landing', 'tinh': None, 'ads': bool(T.get('ads')), 'sitemap': False, 'sua_tay': ['title', 'loai', 'tinh', 'tu_khoa_chinh']}
            L.append(e)
        e.update(title=T['title'], tu_khoa_chinh=T['kw'], robots=t['robots'])
        json.dump(L, open(TR.OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    luu_so(d)
    day([SO, 'data/trang.json'], 'ladypage: ghi so ' + slug)
    print('da ghi %s: id %s, %d khoi, %s' % (slug, t['id'], len(t['khoi']), t['robots']))


def mo(slug):
    t = so()['trang'].get(slug) or {}
    if not t.get('id'):
        sys.exit('trang chua tao tren Light')
    sha = run('git', 'rev-parse', 'origin/main').stdout.strip()
    print('Thao da xem trang + gui thu form chua? Roi moi chay (tab EditViewLight?url=thu-repo):\n  %sawait __lp.mo(%s,%s)\n  -> python3 tools/lp.py ghi %s \'<json tra ve>\'; gui Thao link de lap chi muc' % (NAP % (REPO, sha), json.dumps(slug), json.dumps(sha), slug))


def ds():
    for s, t in sorted(so()['trang'].items(), key=lambda x: (not os.path.exists(f_(x[0])), x[0])):
        print('/%-28s %-7s %-16s %s%s%s' % (s, t.get('id') or '-', t.get('robots', ''), 'chu gon' if os.path.exists(f_(s)) else t.get('sinh', ''),
              '  CHO DAN: %d' % len(t['cho_dan']) if t.get('cho_dan') else '', '  CON: ' + '; '.join(t['con']) if t.get('con') else ''))


def main(a):
    c, n = (a[0] if a else ''), len(a)
    s = a[1].strip('/') if n > 1 else ''
    if c == 'ds':
        ds()
    elif c == 'y' and n == 2:
        subprocess.run([sys.executable, 'tools/bai.py', 'y', a[1]])
    elif c == 'mau':
        print(doc(f_(s or 'goi-sky-fpt')))
    elif c == 'viet' and n == 1:
        viet(sys.stdin.read())
    elif c == 'dung' and n == 2:
        sys.exit(0 if cham(dung(s)) else 1)
    elif c == 'xem' and n >= 2:
        sys.exit(1 if xem(s, a[2:]) else 0)
    elif c == 'xong' and n == 2:
        xong(s)
    elif c == 'ghi' and n == 3:
        ghi(s, a[2])
    elif c == 'mo' and n == 2:
        mo(s)
    elif c == 'sinh' and n == 1:
        for p in sorted(glob.glob('ladypage/*.txt')):
            dung(os.path.basename(p)[:-4], True)
    else:
        sys.exit(doc(__file__).split('\nimport')[0])


if __name__ == '__main__':
    main(sys.argv[1:])
