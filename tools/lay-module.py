#!/usr/bin/env python3
# Usage: python3 tools/lay-module.py <slug> <copNNN> <out.html> [--html saved_page.html]
# Pull one freecustom module from the live page into a copN file (for __ghPut).
# Strips the ws1FreeCustomGroup wrapper, JS state classes (--js-*) and empty style="" saved by the editor.
import re
import sys
import urllib.request


def page(slug, local):
    if local:
        return open(local, encoding='utf-8').read()
    req = urllib.request.Request('https://fptwifishop.vn/' + slug.strip('/'), headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=60).read().decode('utf-8')


def section(t, cop):
    m = re.search(r'<section[^>]*class="[^"]*w1-freecustom-' + cop + r'[ "][^>]*>', t)
    if not m:
        sys.exit('no section ' + cop)
    depth, s = 1, m.end()
    for mm in re.finditer(r'<(/?)section\b', t[s:]):
        depth += -1 if mm.group(1) else 1
        if depth == 0:
            return t[s:s + mm.start()]
    sys.exit('unclosed section ' + cop)


def clean_html(part):
    part = re.sub(r'\s+[\w-]+--js-[\w-]+(?=[\s"])', '', part)
    part = re.sub(r'(class="[^"]*?)\s+"', r'\1"', part)
    part = re.sub(r'\s+style=""', '', part)
    return part


def main():
    a = sys.argv[1:]
    local = None
    if '--html' in a:
        i = a.index('--html')
        local = a[i + 1]
        a = a[:i] + a[i + 2:]
    if len(a) != 3:
        sys.exit(__doc__ or 'usage: lay-module.py <slug> <copNNN> <out.html> [--html file]')
    slug, cop, out = a
    inner = section(page(slug, local), cop).strip()
    w = re.match(r'<div class="ws1FreeCustomGroup[^"]*"[^>]*>([\s\S]*)</div>$', inner)
    code = w.group(1) if w else inner
    parts = re.split(r'(<(?:style|script)\b[^>]*>[\s\S]*?</(?:style|script)>)', code)
    code = ''.join(p if re.match(r'<(style|script)\b', p) else clean_html(p) for p in parts)
    code = re.sub(r'<(style|script) style="">', r'<\1>', code)
    code = re.sub(r'w1-freecustom-' + cop + r'\b', 'w1-freecustom-copN', code)
    left = re.findall(r'\b' + cop + r'\b', code)
    open(out, 'w', encoding='utf-8').write(code.strip() + '\n')
    print(out, len(code), 'copN x%d' % code.count('copN'), ('WARN bare ' + cop + ' x%d' % len(left)) if left else '')


if __name__ == '__main__':
    main()
