#!/usr/bin/env python3
# python3 templates/tinh/build_khung.py data/tinh-<tinh>.json
# -> modules/lap-mang-fpt-<tinh>/vi-sao-chon_copN.html (+ quy-trinh_copN.html when not same-day)
# data thong_tin.lap: trong_ngay | 24h | hen_lich ; thong_tin.vung_chu: area words for the label
import html
import json
import os
import sys

T = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding='utf-8'))
TT = D.get('thong_tin', {})
LAP = TT.get('lap') or ('trong_ngay' if TT.get('lap_trong_ngay') else 'hen_lich')
VC = TT.get('vung_chu') or sys.exit('data thong_tin.vung_chu missing')
dst = os.path.join('modules', 'lap-mang-fpt-' + D['slug'])
os.makedirs(dst, exist_ok=True)

NUM = {'trong_ngay': ('Trong ngày', 'thường có mạng ngay trong ngày ở %s'),
       '24h': ('24 giờ', 'thường có mạng trong ngày hoặc trong 24 giờ ở %s'),
       'hen_lich': ('Theo phường', 'báo giá đúng phường/xã ở %s')}[LAP]
v = open(os.path.join(T, 'vi-sao-chon_copN.html'), encoding='utf-8').read()
v = v.replace('{{NUM}}', NUM[0]).replace('{{LABEL}}', html.escape(NUM[1] % VC, quote=False))
open(os.path.join(dst, 'vi-sao-chon_copN.html'), 'w', encoding='utf-8').write(v)
print(dst + '/vi-sao-chon_copN.html', LAP)

QT = {'hen_lich': [('Cần mạng gấp? Kết nối trong ngày</h3>', 'Cần mạng gấp? Gọi ngay</h3>'),
                   ('Kết nối trong ngày</h3>', 'Hẹn lịch kết nối</h3>'),
                   ('Tư vấn xong là dùng được mạng ngay trong ngày.</p>', 'Nhân viên FPT kiểm tra hạ tầng tại địa chỉ và hẹn lịch kết nối với anh/chị.</p>'),
                   ('Đăng ký hôm nay, gọi ngay để được ưu tiên xếp lịch kết nối trong ngày.</p>', 'Gọi 0933 000 870 để được kiểm tra hạ tầng và xếp lịch kết nối sớm nhất tại khu vực của anh/chị.</p>')],
      '24h': [('Cần mạng gấp? Kết nối trong ngày</h3>', 'Cần mạng gấp? Gọi ngay</h3>'),
              ('Kết nối trong ngày</h3>', 'Kết nối trong 24 giờ</h3>'),
              ('Tư vấn xong là dùng được mạng ngay trong ngày.</p>', 'Tuỳ khu vực, có mạng ngay trong ngày hoặc trong vòng 24 giờ.</p>'),
              ('Đăng ký hôm nay, gọi ngay để được ưu tiên xếp lịch kết nối trong ngày.</p>', 'Đăng ký hôm nay, gọi ngay để được ưu tiên xếp lịch, nhiều khu vực có mạng ngay trong ngày.</p>')]}
q = os.path.join(dst, 'quy-trinh_copN.html')
if LAP in QT:
    s = open(os.path.join(T, 'quy-trinh_copN.html'), encoding='utf-8').read()
    for a, b in QT[LAP]:
        if s.count(a) != 1:
            sys.exit('quy-trinh template changed: ' + a)
        s = s.replace(a, b)
    open(q, 'w', encoding='utf-8').write(s)
    print(q)
elif os.path.exists(q):
    print('WARN %s exists but lap=trong_ngay -> paste templates/tinh/quy-trinh_copN.html instead' % q)
