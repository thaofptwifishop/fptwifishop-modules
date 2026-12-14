#!/usr/bin/env python3
"""Khoi khuyen mai dung chung (templates/km) gan vao module bang gia.
khoi(mac) -> '<style>..</style><script>..</script>' hoac '' neu khong co dot KM nao co bang_gia + data/km-<ma>.json.
Dot KM moi: them bang_gia trong data/chung.json, Thao chay quet-km.js, chep ket-qua-gia/km-<ma>.json vao data/, build lai module."""
import json, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ds():
    ch = json.load(open(os.path.join(R, 'data', 'chung.json'), encoding='utf-8'))
    out = []
    for k in ch.get('dot_khuyen_mai', []):
        bg = k.get('bang_gia')
        f = os.path.join(R, 'data', 'km-%s.json' % k['ma'].lower())
        if not bg or not os.path.exists(f):
            continue
        n = json.load(open(f, encoding='utf-8'))
        out.append({'ma': k['ma'], 'tu': k['tu'], 'den': k['den'], 'pt': bg['phan_tram'], 'thang': bg['so_thang'],
                    'nhan': bg['nhan'], 'ghi': bg['ghi_chu'], 'an': bg.get('an_dong', ''), 'td': bg.get('tieu_de'),
                    'nhom': n['nhom']})
    return out


def khoi(mac):
    d = ds()
    if not d:
        return ''
    css = open(os.path.join(R, 'templates', 'km', 'km.css'), encoding='utf-8').read().strip()
    js = open(os.path.join(R, 'templates', 'km', 'km.js'), encoding='utf-8').read().strip()
    cfg = json.dumps({'mac': mac, 'ds': d}, ensure_ascii=False, separators=(',', ':'))
    return '<style>\n' + css + '\n</style><script>\n' + js.replace('__KM__', cfg) + '\n</script>'


if __name__ == '__main__':
    print(json.dumps(ds(), ensure_ascii=False)[:500])
