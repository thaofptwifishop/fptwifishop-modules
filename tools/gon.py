#!/usr/bin/env python3
# Compact text <-> article HTML. No repo dependency, so it also runs alone on the Mac (tools/bai.sh).
#   python3 gon.py <page-or-article.html> [dan-y | 10-30 | "chu can tim"]   numbered compact view
# Compact syntax (1 line = 1 block):
#   ## H2   ### H3   - item   1. Buoc :: mo ta   | a | b |  (first row = header, \| = a real |)   text = <p>
#   ! hop Luu y   ? hop Meo   >> hop tra loi   ## FAQ   [ẢNH 1]   ![alt](src 1200x630)
#   **dam**   [chu](/link)   `code`   <br> xuong dong   § = 0933 000 870 co link goi   {THE_GOI:...} {GIA:...} va <html> giu nguyen
# A step box is ONE block (view, edit, delete); steps are numbered 1..n again after an edit. Wrong markup is refused with its line number.
import html
import re
import sys

BLOCK = set('p h1 h2 h3 h4 h5 h6 ul ol li table thead tbody tfoot tr div section article figure figcaption details summary blockquote dl dt dd header footer main aside nav hr form'.split())
VOID = {'hr'}
THE = ('GIA', 'GIASO', 'BANG_GIA', 'THE_GOI', 'THE_COMBO', 'THE_WIFI7', 'THE_ANTAM', 'PHONG_GIAO_DICH')
RIENG = r'\{(?:BANG_GIA|THE_\w+|PHONG_GIAO_DICH):[^}]+\}'
HTML = r'</?(?:p|div|ul|ol|li|table|thead|tbody|tr|h[1-6]|figure|details|section|iframe|script|style)\b'
LUU_Y = 'background:#FFF4E5;border-left:4px solid #F26F21;padding:10px 14px;border-radius:6px;'
MEO = 'background:#EAF4FF;border-left:4px solid #0A5DAA;padding:10px 14px;border-radius:6px;'
TEL = '<a href="tel:0933000870">0933 000 870</a>'
TOK = re.compile(r'<!--(?!\s*ẢNH).*?-->|<(script|style|svg|noscript)\b.*?</\1\s*>|<(/?)([a-zA-Z][a-zA-Z0-9]*)\b(?:"[^"]*"|\'[^\']*\'|[^>"\'])*>', re.S)
KHO = re.compile(r'<(img|iframe|video|input|button)\b', re.I)


def article(s):
    """Body of a live Light page; an article file is returned unchanged."""
    i = s.find('data-productname="sub"')
    if i < 0:
        return s
    i = s.find('>', i) + 1
    depth = 1
    for m in re.finditer(r'<(/?)div\b', s[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return s[i:i + m.start()].strip()
    return s[i:]


def meta(s):
    def g(p):
        m = re.search(p, s, re.I | re.S)
        return html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
    return dict(title=g(r'<title>(.*?)</title>'), h1=g(r'<h1[^>]*>(.*?)</h1>'), desc=g(r'<meta name="description" content="([^"]*)"'))


def view(x):
    """inner HTML -> readable text; unknown formatting tags are dropped."""
    x = re.sub(r'<!--\s*(ẢNH \d+)\s*-->', r'[\1]', x)
    x = re.sub(r'<!--.*?-->|<(script|style|svg|noscript)\b.*?</\1\s*>', ' ', x, flags=re.S)
    x = re.sub(r'<a\b[^>]*href="tel:0933000870"[^>]*>\s*(?:<[^>]+>\s*)*0933[ .]?000[ .]?870\s*(?:<[^>]+>\s*)*</a>', '§', x)

    def img(m):
        a = re.search(r'\balt="([^"]*)"', m.group(0))
        return '[ảnh: %s]' % (a.group(1) if a else '')
    x = re.sub(r'<img\b[^>]*>', img, x)
    x = re.sub(r'<iframe\b[^>]*>', '[video]', x)

    def link(m):
        h = re.search(r'\bhref="([^"]*)"', m.group(1))
        t = re.sub(r'<[^>]+>', '', m.group(2)).strip()
        return '[%s](%s)' % (t, h.group(1).replace('https://fptwifishop.vn/', '/')) if h and t else t
    x = re.sub(r'<a\b([^>]*)>(.*?)</a>', link, x, flags=re.S)
    x = re.sub(r'</?(?:strong|b)\b[^>]*>', '**', x)
    x = re.sub(r'</?code\b[^>]*>', '`', x)
    if re.search(r'<t[dh]\b', x):
        x = x.replace('|', '\\|')
    x = re.sub(r'</t[dh]>\s*<t[dh]\b[^>]*>', ' | ', x)
    x = re.sub(r'\s*<br\s*/?>\s*', '\x01', x)
    x = html.unescape(re.sub(r'<[^>]+>', '', x))
    x = re.sub(r'\s+', ' ', x).strip().replace('\x01', '<br>')
    return re.sub(r'\*\*\s*\*\*', '', x)


def phang(b):
    """block text without markup, for matching words"""
    return re.sub(r'\s+', ' ', re.sub(r'<br>| :: ', ' ', re.sub(r'\*\*|`|\[([^\]]*)\]\([^)]*\)', r'\1', b['text']).replace('§', '0933 000 870'))).strip()


def cac_buoc(s):
    """{start of a step box: (end, number, start of its text, end of its text)}; a box that holds other blocks is left out"""
    out = {}
    for m in re.finditer(r'<div class="step-box"[^>]*>', s):
        d = 1
        for x in re.finditer(r'<(/?)div\b[^>]*>', s[m.end():]):
            d += -1 if x.group(1) else 1
            if not d:
                break
        else:
            continue
        e = m.end() + x.start()
        k = re.match(r'\s*<div class="step-num">\s*([^<]*?)\s*</div>', s[m.end():e])
        if k and view(s[m.end() + k.end():e]) and not re.search(r'<(?:%s)\b' % '|'.join(BLOCK), s[m.end() + k.end():e]):
            out[m.start()] = (m.end() + x.end(), k.group(1), m.end() + k.end(), e)
    return out


def chu_buoc(x):
    m = re.fullmatch(r'\s*(.*?)\s*<br\s*/?>\s*<span class="step-sub">(.*?)</span>\s*', x, re.S)
    if not m:
        return view(x)
    return view(re.sub(r'^<strong>((?:(?!</?strong>).)*)</strong>$', r'\1', m.group(1), flags=re.S)) + ' :: ' + view(m.group(2))


def blocks(s):
    """Text runs between block tags: start/end = inner span, a/b = whole element when the run fills it. A step box = 1 block, tag 'buoc'."""
    out, stack, cur, last_open = [], [], 0, None
    SB, het = cac_buoc(s), 0

    def flush(end, close_end=None, close_tag=None):
        raw = s[cur:end]
        t = view(raw)
        if not t or not re.search(r'[\w§]', t):
            return
        tag = stack[-1][0] if stack else ''
        leaf = bool(stack and last_open is stack[-1] and close_tag == tag)
        out.append(dict(tag=tag, open=s[stack[-1][1]:stack[-1][2]] if stack else '', start=cur, end=end, leaf=leaf,
                        a=stack[-1][1] if leaf else cur, b=close_end if leaf else end, text=t, raw=raw))
    for m in TOK.finditer(s):
        if m.start() < het:
            continue
        t = (m.group(3) or '').lower()
        if m.start() in SB:
            flush(m.start())
            z, so, x, y = SB[m.start()]
            out.append(dict(tag='buoc', so=so, open=m.group(0), start=x, end=y, leaf=True, a=m.start(), b=z, text=chu_buoc(s[x:y]), raw=s[x:y]))
            cur = het = z
            last_open = None
            continue
        if m.group(1) and m.start() == cur:
            cur = m.end()
            continue
        if t not in BLOCK:
            continue
        if m.group(2):
            flush(m.start(), m.end(), t)
            for k in range(len(stack) - 1, -1, -1):
                if stack[k][0] == t:
                    del stack[k:]
                    break
            last_open = None
        else:
            flush(m.start())
            if t not in VOID:
                stack.append((t, m.start(), m.end()))
                last_open = stack[-1]
        cur = m.end()
    flush(len(s))
    for i, b in enumerate(out, 1):
        b['n'] = i
    return out


def mark(b):
    t, o = b['tag'], b['open']
    if t in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
        return '#' * int(t[1]) + ' '
    if t == 'li':
        return '- '
    if t == 'tr':
        return '| '
    if t == 'buoc':
        return b['so'] + '. '
    if '#FFF4E5' in o or 'warn-box' in o:
        return '! '
    if '#EAF4FF' in o or 'tip-box' in o:
        return '? '
    return ''


def show(s, loc=''):
    bs = blocks(s)
    if loc == 'dan-y':
        n, h = {}, None
        for b in bs:
            if b['tag'] in ('h2', 'h3'):
                h = b['n']
            elif h:
                n[h] = n.get(h, 0) + len(b['text'].split())
        pick = [b for b in bs if b['tag'] in ('h1', 'h2', 'h3')]
        return '\n'.join('%d %s%s (%d chữ)' % (b['n'], mark(b), b['text'], n.get(b['n'], 0)) for b in pick)
    m = re.fullmatch(r'(\d+)(?:-(\d+))?', loc)
    if m:
        bs = [b for b in bs if int(m.group(1)) <= b['n'] <= int(m.group(2) or m.group(1))]
    elif loc:
        bs = [b for b in bs if loc.lower() in b['text'].lower()]
    return '\n'.join('%d %s%s' % (b['n'], mark(b), b['text']) for b in bs)


def chinh_ta(t):
    """Fix brand spelling outside links, tags and {..}."""
    p = re.split(r'(\]\([^)]*\)|<[^>]*>|\{[^}]*\}|https?:\S+|[\w./-]*/[\w./-]+|[\w-]+\.(?:vn|com)\b)', t)
    for i in range(0, len(p), 2):
        p[i] = re.sub(r'\b(?:wifi|Wifi|WIFI)\b', 'WiFi', re.sub(r'\b(?:fpt|Fpt)\b', 'FPT', p[i]))
        p[i] = re.sub(r'\b[Hh]i [Ff][Pp][Tt]\b', 'Hi FPT', p[i])
    return ''.join(p)


LINK = r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)'
ANH = r'!\[([^\]]*)\]\((\S+) (\d+)x(\d+)\)'


def chuan(x):
    """one source line, small slips fixed: other bullets, 1), spaces in an image name, § inside a link text"""
    x = re.sub(r'^[*•+–]\s+', '- ', x.strip())
    x = re.sub(r'^(\d+)\)\s+', r'\1. ', x)
    x = re.sub(r'(!\[[^\]]*\]\()\s*([^)]+?)\s+(\d+x\d+\))', lambda m: m.group(1) + m.group(2).replace(' ', '%20') + ' ' + m.group(3), x)
    return re.sub(r'(?<!!)\[[^\]]*§[^\]]*\](?=\()', lambda m: m.group(0).replace('§', '0933 000 870'), x)


def soi(L):
    """markup that would end up as plain characters on the page -> ['dong 3: ...']"""
    ra = []
    for i, x in enumerate(L, 1):
        def bao(m):
            ra.append('%s%s: %s' % ('dong %d: ' % i if len(L) > 1 else '', m, x[:80]))
        for k in re.findall(r'\{\s*([A-Za-z_\d]+)\s*[:}]', x):
            if k not in THE:
                bao('khong co the {%s} (co: %s)' % (k, ', '.join(THE)))
        if re.search(RIENG, x) and not re.fullmatch(RIENG, x):
            bao('the gia phai dung rieng 1 dong')
        if not x or re.match(HTML, x):
            continue
        if re.match(r'#(?!#)|#{5}|#{2,4}[^\s#]', x):
            bao('chi dung "## " va "### " (tieu de bai nam o dong title:)')
        if re.match(r'>(?!> )', x):
            bao('hop tra loi viet ">> "')
        if re.match(r'(?:\d+\.|-|!|\?)[^\s\d.,!?-]', x) and not re.match(r'!\[', x):
            bao('thieu dau cach sau ky hieu dau dong')
        if x.count('**') % 2:
            bao('** khong du cap')
        c = re.sub(ANH, '', re.sub(r'`[^`]*`', '', x))
        if '![' in c:
            bao('anh phai la ![alt](/Files/224/x.jpg 1200x630)')
        elif '](' in re.sub(LINK, '', c):
            bao('link phai la [chu](/duong-dan), khong dau cach')
        if ' :: ' in x and not re.match(r'\d+\. ', x) and not x.startswith('|'):
            bao('" :: " chi dung cho buoc "1. Viec :: mo ta"')
    return ra


def o_bang(r):
    return [c.replace('\x02', '|') for c in re.split(r'\s*\|\s*', r.replace('\\|', '\x02').strip().strip('|').strip())]


def inline(t):
    t = chinh_ta(t.strip())
    t = re.sub(r'&(?!#?\w+;)', '&amp;', t)
    t = re.sub(r'<(?![a-zA-Z/!])', '&lt;', t)
    t = re.sub(r'`([^`]+)`', lambda m: '<code>%s</code>' % html.escape(html.unescape(m.group(1)), quote=False), t)
    t = re.sub(ANH, lambda m: '<img src="%s" alt="%s" width="%s" height="%s" loading="lazy" style="max-width:100%%;height:auto;">' % (m.group(2), m.group(1).replace('"', '&quot;'), m.group(3), m.group(4)), t)
    t = re.sub(r'\[(ẢNH \d+)\]', r'<!-- \1 -->', t)
    t = re.sub(LINK, r'<a href="\2">\1</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return t.replace('§', TEL)


def hop(t, nhan, style):
    t = re.sub(r'^\**%s:?\**:?\s*' % nhan, '', t.strip())
    return '<p style="%s"><strong>%s:</strong> %s</p>' % (style, nhan, inline(t))


def compile_(txt, bare=False):
    """Compact text -> HTML. bare=True: only <li>/<tr> rows without their <ul>/<table> wrapper. ValueError lists every wrong line."""
    out, L, i = [], [chuan(x) for x in txt.strip('\n').split('\n')], 0
    hong = soi(L)

    def take(p):
        nonlocal i
        r = []
        while i < len(L) and re.match(p, L[i]):
            r.append(L[i])
            i += 1
        return r
    while i < len(L):
        x = L[i]
        if not x:
            i += 1
        elif x.startswith('- '):
            li = '\n'.join('<li>%s</li>' % inline(r[2:]) for r in take(r'- '))
            out.append(li if bare else '<ul>\n%s\n</ul>' % li)
        elif re.match(r'\d+\. ', x):
            for r in take(r'\d+\. '):
                n, r = r.split('. ', 1)
                a, _, b = r.partition(' :: ')
                a = inline(a)
                out.append('<div class="step-box">\n<div class="step-num">%s</div>\n%s%s\n</div>' % (
                    n, a if '<strong>' in a or not b else '<strong>%s</strong>' % a, '<br><span class="step-sub">%s</span>' % inline(b) if b else ''))
        elif x.startswith('|'):
            rows = [o_bang(r) for r in take(r'\|') if not re.fullmatch(r'[|\s:-]+', r)]
            n = max({len(r) for r in rows} or {0}, key=[len(r) for r in rows].count, default=0)
            hong += ['bang lech so cot (%d, bang co %d): | %s' % (len(r), n, ' | '.join(r)[:80]) for r in rows if len(r) != n]
            if not rows or len(rows) < 2 and not bare:
                hong.append('bang phai co dong tieu de + it nhat 1 dong: ' + x[:80])
                continue
            tr = lambda r, t: '<tr>%s</tr>' % ''.join('<%s>%s</%s>' % (t, inline(c), t) for c in r)
            if bare:
                out += [tr(r, 'td') for r in rows]
            else:
                out.append('<table>\n<thead>%s</thead>\n<tbody>\n%s\n</tbody>\n</table>' % (tr(rows[0], 'th'), '\n'.join(tr(r, 'td') for r in rows[1:])))
        else:
            i += 1
            m = re.match(r'(#{2,4}) (.+)', x)
            if m and re.fullmatch(r'FAQ|Câu hỏi thường gặp', m.group(2).strip()):
                out.append('\n<h2 class="faq-h2">Câu hỏi thường gặp</h2>')
            elif m:
                k = len(m.group(1))
                out.append('%s<h%d>%s</h%d>' % ('\n' if k == 2 else '', k, inline(m.group(2)), k))
            elif x.startswith('! '):
                out.append(hop(x[2:], 'Lưu ý', LUU_Y))
            elif x.startswith('? '):
                out.append(hop(x[2:], 'Mẹo', MEO))
            elif x.startswith('>> '):
                out.append('<div class="answer-box">\n%s\n</div>' % inline(x[3:]))
            elif re.fullmatch(r'\[ẢNH \d+\]|!\[[^\]]*\]\(\S+ \d+x\d+\)', x):
                out.append('<p style="text-align:center;">%s</p>' % inline(x))
            elif re.fullmatch(RIENG, x) or re.match(HTML, x):
                out.append(x)
            elif not re.fullmatch(r'-{3,}|\*{3,}', x):
                out.append('<p>%s</p>' % inline(x))
    if hong:
        raise ValueError('\n'.join(hong))
    return '\n'.join(out)


def doi_so(body, k):
    """steps typed in an edit take the numbers of the place they go to; 0 = one more than the step before (danh_so fills it in)"""
    L = [x for x in body.split('\n') if x.strip()]
    if not all(re.match(r'\d+[.)] ', x) for x in L):
        return body
    return '\n'.join(re.sub(r'^\d+[.)]', '%s.' % (0 if i else k), x) for i, x in enumerate(L))


def danh_so(s):
    """steps 1..n inside each H2/H3 section; a number lower than the one before starts a new list"""
    ra = []
    for p in re.split(r'(?=<h[23]\b)', s):
        truoc, n = 0, 0

        def rep(m):
            nonlocal truoc, n
            x = int(m.group(2))
            n = 1 if 0 < x < truoc else n + 1
            truoc = x or truoc
            return '%s%d%s' % (m.group(1), n, m.group(3))
        ra.append(re.sub(r'(<div class="step-num">\s*)(\d+)(\s*</div>)', rep, p))
    return ''.join(ra)


LENH = re.compile(r'@(\d+)(?:-(\d+))?([=x+])(?:\s+|$)(.*)')


def patch(s, txt):
    """Apply edit lines. Returns (new html, log lines). Raises ValueError, nothing applied, on the first bad line."""
    B = {b['n']: b for b in blocks(s)}
    cmds, rep = [], []
    for line in txt.strip('\n').split('\n'):
        m = LENH.match(line)
        if m:
            cmds.append([int(m.group(1)), int(m.group(2) or m.group(1)), m.group(3), [m.group(4)] if m.group(4) else []])
        elif line.startswith('~') and ' => ' in line:
            rep.append(line[1:].split(' => ', 1))
        elif cmds and not rep:
            cmds[-1][3].append(line)
        elif line.strip():
            raise ValueError('khong hieu dong: ' + line[:80])
    ed, log, buoc = [], [], False
    for a, z, op, body in cmds:
        if a not in B or z not in B or z < a:
            raise ValueError('khong co khoi %d-%d (bai co %d khoi)' % (a, z, len(B)))
        body = '\n'.join(body).strip()
        la = {B[n]['tag'] for n in range(a, z + 1)}
        if 'buoc' in la or re.search(r'(?m)^\d+[.)] ', body):
            buoc = True
        if op == 'x':
            for n in range(a, z + 1):
                ed.append((B[n]['a'], B[n]['b'], ''))
            log.append('xoa %s: %s' % (a if a == z else '%d-%d' % (a, z), B[a]['text'][:60]))
            continue
        if not body:
            raise ValueError('@%d%s thieu noi dung' % (a, op))
        b = B[z]
        if op == '+':
            same = (b['tag'] == 'li' and body.startswith('- ')) or (b['tag'] == 'tr' and body.startswith('|'))
            p = b['b']
            if not same:
                p = ngoai(s, b)
            elif b['tag'] == 'tr':
                cot(b, body)
                k = re.compile(r'\s*</thead>\s*<tbody[^>]*>').match(s, p)
                if k:
                    p = k.end()
            ed.append((p, p, '\n' + compile_(doi_so(body, 0) if b['tag'] == 'buoc' else body, same)))
            log.append('them sau %d: %s' % (z, body[:60]))
            continue
        for n in range(a, z + 1):
            if KHO.search(B[n]['raw']):
                raise ValueError('khoi %d co anh/video, dung ~cu => moi hoac xoa roi them lai' % n)
        one = '\n' not in body and a == z
        if one and not (B[a]['tag'] == 'tr' and body.startswith('|')):
            body = chuan(body)
        if one and B[a]['tag'] == 'buoc' and not re.match(r'(#{2,4} |- |\||! |\? |>> |<|\{[BTP])', body):
            body, one = '%s. %s' % (B[a]['so'], re.sub(r'^\d+\. ', '', body)), False
        elif la == {'buoc'}:
            body, one = doi_so(body, B[a]['so']), False
        if one and B[a]['tag'] != 'tr':
            k = mark(B[a])
            if re.match(r'\d+\. ', body) and re.match(r'\d+\. ', B[a]['text']):
                pass  # old paragraph typed as "1. ..." stays a paragraph
            elif re.match(r'(#{2,4} |- |\d+\. |\||! |\? |>> |\{[BTP])', body) and not (k and body.startswith(k)):
                one = False
            elif k and body.startswith(k):
                body = body[len(k):]
        if one and B[a]['tag'] == 'tr':
            c = o_bang(body)
            hong = soi(['| ' + body.strip().strip('|')])
            if hong:
                raise ValueError('khoi %d: %s' % (a, hong[0]))
            cells = list(re.finditer(r'(<t([dh])\b[^>]*>)(.*?)(</t\2>)', B[a]['raw'], re.S))
            if len(c) != len(cells):
                raise ValueError('khoi %d co %d cot, dong moi co %d' % (a, len(cells), len(c)))
            new = B[a]['raw']
            for m, v in reversed(list(zip(cells, c))):
                new = new[:m.start(3)] + inline(v) + new[m.end(3):]
            ed.append((B[a]['start'], B[a]['end'], new))
        elif one:
            hong = soi([body])
            if hong:
                raise ValueError('khoi %d: %s' % (a, hong[0]))
            t = inline(body)
            for nhan in ('Lưu ý', 'Mẹo'):
                if mark(B[a]) in ('! ', '? ') and '<strong>%s:</strong>' % nhan in B[a]['raw']:
                    t = '<strong>%s:</strong> %s' % (nhan, re.sub(r'^(<strong>)?%s:?(</strong>)?:?\s*' % nhan, '', t))
            ed.append((B[a]['start'], B[a]['end'], t))
        else:
            tag = la
            same = (tag == {'li'} and all(x.startswith('- ') for x in body.split('\n') if x.strip())) or (tag == {'tr'} and all(x.startswith('|') for x in body.split('\n') if x.strip()))
            if tag & {'li', 'tr'} and not same:
                raise ValueError('khoi %d-%d la danh sach/bang: thay bang dong "- " / "|", hoac xoa (x) roi them (+)' % (a, z))
            for n in range(a + 1, z + 1):
                ed.append((B[n]['a'], B[n]['b'], ''))
            x, y = B[a]['a'], B[a]['b']
            c = s[x:y]  # a price tag standing alone: its span holds the line breaks around it, keep them
            ed.append((x + len(c) - len(c.lstrip()), y - len(c) + len(c.rstrip()), compile_(body, same)))
        log.append('sua %s: %s' % (a if a == z else '%d-%d' % (a, z), B[a]['text'][:60]))
    ed.sort(key=lambda e: (e[0], e[1]))
    for p, q in zip(ed, ed[1:]):
        if q[0] < p[1]:
            raise ValueError('hai lenh sua trung cho, tach ra 2 lan')
    for x, y, v in reversed(ed):
        s = s[:x] + v + s[y:]
    for old, new in rep:
        s, k = thay(s, old.strip(), new.strip())
        log.append('thay %d cho: %s' % (k, old.strip()[:60]))
    for _ in range(3):
        s = re.sub(r'<(ul|ol|tbody|thead|tr|table)\b[^>]*>\s*</\1>\n?|<div class="(?:step-box|step-num|answer-box)"[^>]*>\s*</div>\n?', '', s)
    if buoc:
        s = danh_so(s)
    return re.sub(r'\n{3,}', '\n\n', s), log


def cot(b, body):
    """new rows must have as many cells as the table"""
    co = len(re.findall(r'<t[dh]\b', b['raw']))
    for r in body.split('\n'):
        if r.strip() and co and len(o_bang(r)) != co:
            raise ValueError('bang co %d cot, dong moi co %d: %s' % (co, len(o_bang(r)), r[:80]))


def ngoai(s, b):
    """End of the list/table/step box that holds block b (or of b itself)."""
    p, stack = b['b'], []
    for m in TOK.finditer(s):
        t = (m.group(3) or '').lower()
        if m.group(1) or t not in ('ul', 'ol', 'table', 'div', 'details'):
            continue
        if not m.group(2):
            stack.append((t, m.start(), m.group(0)))
        elif stack:
            o = stack.pop()
            if o[1] < b['a'] and m.start() >= b['b'] and (o[0] in ('ul', 'ol', 'table', 'details') or 'class="step-box"' in o[2] or 'answer-box' in o[2]):
                p = m.end()
    return p


def thay(s, old, new):
    """Replace text even when tags or &nbsp; sit between words; <script> JSON is updated too. Attributes are never touched."""
    if new == '""':
        new = ''
    old = old.replace('**', '')
    if re.search(r'\*\*|\]\(| :: |`|\{(?!GIA|GIASO)', new) or re.search(r' :: |<br>|\]\(', old):
        raise ValueError('"~cu => moi" chi thay chu tron (khong **, link, ::, <br>): dung @so= cho cho nay: ' + (old + ' => ' + new)[:90])
    pat = r'(?:\s|&nbsp;)+'.join(re.escape(html.escape(w, quote=False)) for w in old.replace('§', '0933 000 870').split())
    nw = chinh_ta(new.replace('§', '0933 000 870'))
    n = 0

    def rep(m):
        nonlocal n
        n += 1
        return html.escape(nw, quote=False)
    if not nw:  # words taken out: no double space, no space before . , ; : ! ? )
        pat = r'(?:[ \t]+%s(?=[ \t]|[.,;:!?)]|$)|%s)' % (pat, pat)
    parts = re.split(r'(<style\b.*?</style>|<script\b(?![^>]*ld\+json).*?</script>|<[^>]+>)', s, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(pat, rep, parts[i])
    if not n:
        raise ValueError('khong thay "%s" (chu nam trong nhieu the thi dung @so= )' % old[:80])
    return ''.join(parts), n


if __name__ == '__main__':
    if not sys.argv[1:]:
        sys.exit(open(__file__, encoding='utf-8').read().split('\nimport')[0])
    src = open(sys.argv[1], encoding='utf-8').read()
    if 'data-productname="sub"' in src:
        m = meta(src)
        print('title: %s\ndesc: %s' % (m['title'], m['desc']) + ('\nh1: ' + m['h1'] if m['h1'] != m['title'] else ''))
    a = article(src)
    print('--- %d chữ, %d ảnh' % (len(view(a).replace('<br>', ' ').split()), a.count('<img')))
    print(show(a, sys.argv[2] if len(sys.argv) > 2 else ''))
