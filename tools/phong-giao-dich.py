#!/usr/bin/env python3
# fpt.vn office list (raw JSON) -> data/phong-giao-dich.json (34 provinces, clean names, short hours)
#   python3 tools/phong-giao-dich.py <raw.json> <dd/mm/yyyy>
import collections
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TINH = [
    ('TP. Hồ Chí Minh', 'Nam', [8, 65, 64]), ('Đồng Nai', 'Nam', [61, 651]), ('Tây Ninh', 'Nam', [66, 72]),
    ('Đồng Tháp', 'Nam', [67, 73]), ('Vĩnh Long', 'Nam', [70, 74, 75]), ('Cần Thơ', 'Nam', [71, 79, 711]),
    ('An Giang', 'Nam', [76, 77]), ('Cà Mau', 'Nam', [780, 781]),
    ('Thanh Hóa', 'Trung', [37]), ('Nghệ An', 'Trung', [38]), ('Hà Tĩnh', 'Trung', [39]), ('Quảng Trị', 'Trung', [53, 52]),
    ('Huế', 'Trung', [54]), ('Đà Nẵng', 'Trung', [511, 510]), ('Quảng Ngãi', 'Trung', [55, 60]), ('Gia Lai', 'Trung', [56, 59]),
    ('Đắk Lắk', 'Trung', [500, 57]), ('Khánh Hòa', 'Trung', [58, 68]), ('Lâm Đồng', 'Trung', [63, 62, 501]),
    ('Hà Nội', 'Bắc', [4]), ('Hải Phòng', 'Bắc', [31, 320]), ('Quảng Ninh', 'Bắc', [33]), ('Bắc Ninh', 'Bắc', [241, 240]),
    ('Hưng Yên', 'Bắc', [321, 36]), ('Ninh Bình', 'Bắc', [30, 350, 351]), ('Phú Thọ', 'Bắc', [210, 211, 218]),
    ('Thái Nguyên', 'Bắc', [280, 281]), ('Lào Cai', 'Bắc', [20, 29]), ('Tuyên Quang', 'Bắc', [27, 219]), ('Lạng Sơn', 'Bắc', [25]),
    ('Cao Bằng', 'Bắc', [26]), ('Sơn La', 'Bắc', [22]), ('Điện Biên', 'Bắc', [230]), ('Lai Châu', 'Bắc', [231])]
CU = {8: 'TP. Hồ Chí Minh', 65: 'Bình Dương', 64: 'Bà Rịa - Vũng Tàu', 61: 'Đồng Nai', 651: 'Bình Phước', 66: 'Tây Ninh', 72: 'Long An',
      67: 'Đồng Tháp', 73: 'Tiền Giang', 70: 'Vĩnh Long', 74: 'Trà Vinh', 75: 'Bến Tre', 71: 'Cần Thơ', 79: 'Sóc Trăng', 711: 'Hậu Giang',
      76: 'An Giang', 77: 'Kiên Giang', 780: 'Cà Mau', 781: 'Bạc Liêu', 53: 'Quảng Trị', 52: 'Quảng Bình', 511: 'Đà Nẵng', 510: 'Quảng Nam',
      55: 'Quảng Ngãi', 60: 'Kon Tum', 56: 'Bình Định', 59: 'Gia Lai', 500: 'Đắk Lắk', 57: 'Phú Yên', 58: 'Khánh Hòa', 68: 'Ninh Thuận',
      63: 'Lâm Đồng', 62: 'Bình Thuận', 501: 'Đắk Nông', 31: 'Hải Phòng', 320: 'Hải Dương', 241: 'Bắc Ninh', 240: 'Bắc Giang',
      321: 'Hưng Yên', 36: 'Thái Bình', 30: 'Ninh Bình', 350: 'Nam Định', 351: 'Hà Nam', 210: 'Phú Thọ', 211: 'Vĩnh Phúc', 218: 'Hòa Bình',
      280: 'Thái Nguyên', 281: 'Bắc Kạn', 20: 'Lào Cai', 29: 'Yên Bái', 27: 'Tuyên Quang', 219: 'Hà Giang'}
TEN = {'4633': 'Thạch Thất', '50': 'Quảng Bình', '592': 'Sông Cầu', '4713': 'Đông Hòa', '3853': 'Phú Giáo', '4033': 'Dầu Tiếng',
       '3893': 'Tân Châu', '4163': 'Vũng Liêm', '4453': 'Cái Vồn', '4513': 'Tam Bình', '3963': 'Cái Bè', '3783': 'Gò Công',
       '502': 'Tân Châu', '3913': 'Châu Thành', '4433': 'Hòn Đất', '4443': 'An Biên', '4473': 'Kế Sách', '4583': 'Nhu Gia',
       '4283': 'Cẩm Khê', '4293': 'Đoan Hùng', '2323': 'Lương Sơn', '4493': 'Lạc Thủy', '4313': 'Kim Bôi', '4413': 'Hà Giang', '4423': 'Bắc Quang',
       '4643': 'Nam Sách', '4103': 'Giao Thủy', '4403': 'Xuân Trường', '4723': 'Nghĩa Hưng', '4203': 'Ea Kar', '4273': 'Cư Jút',
       '4373': 'Đắk Mil', '4013': 'Thạnh Xuân', '4673': 'Long Mỹ', '4683': 'Phụng Hiệp', '4323': 'Quảng Lợi', '4333': 'Hoằng Hóa',
       '4343': 'Nông Cống', '4353': 'Thiệu Hóa', '4523': 'Nga Sơn', '4533': 'Triệu Sơn', '4543': 'Thọ Xuân', '4003': 'Đô Lương',
       '4393': 'Nam Đàn', '4693': 'Hương Trà', '3843': 'Cần Giờ', '63': 'La Gi'}
DC = {'4433': 'Số 0539, Quốc lộ 80, Khu phố Tri Tôn, Xã Hòn Đất', '4443': 'Tổ 4, Khu phố 2, Xã An Biên', '4583': 'Ấp Khu 1, Xã Nhu Gia',
      '2323': 'Số 466 đường Trần Phú, Tiểu khu 6, Xã Lương Sơn', '4543': 'Thôn Bắc Tiến, Xã Thọ Xuân'}
# label and schedule on fpt.vn disagree: follow the label
LICH = {'13': 'T2–T7: 8h–12h, 13h30–17h30', '422': 'T2–T7: 8h–12h, 13h30–17h30', '4603': '8h–17h30', '4133': ''}

# offices confirmed by Thao but missing from the fpt.vn list: added after the other offices of the same old province
BO_SUNG = [{'ten': 'Bàu Bàng', 'dia_chi': 'Số 6, Lô B1, Đường DH516, KDC Huỳnh Gia Phát, Lai Uyên, Bàu Bàng',
            'gio': 'Theo giờ làm việc chung của FPT Telecom, đi cuối tuần nên gọi 1900 6600 hỏi trước', 'tinh_cu': 'Bình Dương'}]


def gio(m):
    return '%dh%s' % (m // 60, '%02d' % (m % 60) if m % 60 else '')


def lich(s):
    d = collections.defaultdict(list)
    for x in s:
        d[x['day']].append((x['start'], x['end']))
    nhom, thu = [], [1, 2, 3, 4, 5, 6, 0]
    for t in thu:
        if t not in d:
            continue
        k = ', '.join('%s–%s' % (gio(a), gio(b)) for a, b in sorted(d[t]))
        if nhom and nhom[-1][0] == k and thu.index(t) == thu.index(nhom[-1][1][-1]) + 1:
            nhom[-1][1].append(t)
        else:
            nhom.append([k, [t]])
    ten = lambda t: 'CN' if t == 0 else 'T%d' % (t + 1)
    return '; '.join('%s: %s' % (ten(n[0]) if len(n) == 1 else ten(n[0]) + '–' + ten(n[-1]), k) for k, n in nhom)


def dia_chi(x, tinh, cu):
    a = DC.get(x['id'], x['address']).replace('Ð', 'Đ')
    a = re.sub(r'\s+', ' ', a).strip(' ,.')
    a = re.sub(r',? ?Việt Nam$', '', a)
    a = re.sub(r',? ?(TP\. ?)?Huế, Thừa Thiên Huế$', '', a)
    goc = [tinh, cu, 'TP. Hồ Chí Minh', 'Huế', 'Thanh Hoá', 'Khánh Hoà', 'Đăk Lăk', 'Cấn Thơ', 'Hà Nam', 'Bắc Kạn']
    for _ in range(3):
        for g in goc:
            m = re.search(r'[,\s-]+(?:(?:tỉnh|tĩnh|thành phố|tp\.?)\s*)?' + re.escape(re.sub(r'^TP\. ', '', g)) + r'(?=$| \()', a, flags=re.I)
            if m and m.start() > 5 and not re.search(r'(phường|xã|p\.|huyện|thị xã|trấn|đường)$', a[:m.start()].strip(), re.I):
                a = a[:m.start()] + a[m.end():]
    a = re.sub(r'\s*,[\s,]*', ', ', a).replace('P. .', 'P. ')
    a = re.sub(r'\bP\. ?', 'Phường ', a)
    a = re.sub(r'(?<=, )(phường|xã|khu phố|ấp|đường|huyện|thị trấn|khóm)\b', lambda m: m.group(1).capitalize(), a)
    for b, c in (('LẠc', 'Lạc'), ('kim Bôi', 'Kim Bôi'), ('khổng', 'Khổng'), ('Ngô Văn sở', 'Ngô Văn Sở'), ('Chu văn An', 'Chu Văn An'), ('Lạc trị', 'Lạc Trị'), ('Lagi', 'La Gi'), (' Tp.Vinh', ' TP. Vinh'), ('Giáp xã', 'Giáp, Xã')):
        a = a.replace(b, c)
    a = re.sub(r'\s+', ' ', a).strip(' ,.')
    return a[0].upper() + a[1:]


def main():
    raw = json.load(open(sys.argv[1], encoding='utf-8'))
    g = collections.defaultdict(list)
    for x in raw:
        g[x['provinceId']].append(x)
    ra = []
    for tinh, mien, ids in TINH:
        diem = []
        for i in ids:
            for x in g.pop(i):
                ten = TEN.get(x['id']) or re.sub(r'^FPT Telecom\s*-?\s*', '', x['name']).strip()
                diem.append({'ten': ten, 'dia_chi': dia_chi(x, tinh, CU.get(i, tinh)), 'gio': LICH.get(x['id'], lich(x['schedule'])), 'tinh_cu': CU.get(i, tinh)})
            diem += [b for b in BO_SUNG if b['tinh_cu'] == CU.get(i, tinh)]
        ra.append({'tinh': tinh, 'mien': mien, 'diem': diem})
    assert not g, g.keys()
    out = {'_nguon': 'fpt.vn trang phong giao dich', 'ngay': sys.argv[2], 'tinh': ra}
    json.dump(out, open(os.path.join(R, 'data/phong-giao-dich.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(ra), 'tinh', sum(len(t['diem']) for t in ra), 'diem')


main()
