import subprocess,html,json
O='/mnt/user-data/outputs/lam-anh-34-tinh/'
# slug, ten, tinh cu, (anh trai, anh phai)
T=[("an-giang","An Giang",["An Giang","Kiên Giang"],["Long Xuyên hoặc Châu Đốc","Rạch Giá"]),
("tay-ninh","Tây Ninh",["Tây Ninh","Long An"],["trung tâm Tây Ninh, có thể thấy núi Bà Đen","Tân An hoặc khu dân cư Đức Hòa, Bến Lức"]),
("dong-thap","Đồng Tháp",["Đồng Tháp","Tiền Giang"],["Cao Lãnh hoặc Sa Đéc","Mỹ Tho"]),
("vinh-long","Vĩnh Long",["Vĩnh Long","Bến Tre","Trà Vinh"],["trung tâm Vĩnh Long","trung tâm Bến Tre hoặc Trà Vinh"]),
("ca-mau","Cà Mau",["Cà Mau","Bạc Liêu"],["trung tâm Cà Mau","trung tâm Bạc Liêu"]),
("lam-dong","Lâm Đồng",["Lâm Đồng","Bình Thuận","Đắk Nông"],["Đà Lạt","Phan Thiết"]),
("dak-lak","Đắk Lắk",["Đắk Lắk","Phú Yên"],["Buôn Ma Thuột","Tuy Hòa"]),
("gia-lai","Gia Lai",["Gia Lai","Bình Định"],["Pleiku","Quy Nhơn"]),
("khanh-hoa","Khánh Hòa",["Khánh Hòa","Ninh Thuận"],["Nha Trang","Phan Rang"]),
("da-nang","Đà Nẵng",["Đà Nẵng","Quảng Nam"],["trung tâm Đà Nẵng bên sông Hàn","Tam Kỳ hoặc Hội An"]),
("quang-ngai","Quảng Ngãi",["Quảng Ngãi","Kon Tum"],["trung tâm Quảng Ngãi","trung tâm Kon Tum"]),
("hue","Huế",["Huế"],["khu dân cư hai bên sông Hương"]),
("quang-tri","Quảng Trị",["Quảng Trị","Quảng Bình"],["Đông Hà","Đồng Hới"]),
("ha-tinh","Hà Tĩnh",["Hà Tĩnh"],["trung tâm Hà Tĩnh"]),
("nghe-an","Nghệ An",["Nghệ An"],["trung tâm Vinh"]),
("thanh-hoa","Thanh Hóa",["Thanh Hóa"],["trung tâm Thanh Hóa"]),
("ninh-binh","Ninh Bình",["Ninh Bình","Hà Nam","Nam Định"],["trung tâm Ninh Bình","Nam Định hoặc Phủ Lý"]),
("hung-yen","Hưng Yên",["Hưng Yên","Thái Bình"],["trung tâm Hưng Yên","trung tâm Thái Bình"]),
("hai-phong","Hải Phòng",["Hải Phòng","Hải Dương"],["trung tâm Hải Phòng","trung tâm Hải Dương"]),
("quang-ninh","Quảng Ninh",["Quảng Ninh"],["khu dân cư Hạ Long"]),
("bac-ninh","Bắc Ninh",["Bắc Ninh","Bắc Giang"],["trung tâm Bắc Ninh","trung tâm Bắc Giang"]),
("thai-nguyen","Thái Nguyên",["Thái Nguyên","Bắc Kạn"],["trung tâm Thái Nguyên","trung tâm Bắc Kạn"]),
("phu-tho","Phú Thọ",["Phú Thọ","Vĩnh Phúc","Hòa Bình"],["Việt Trì","Vĩnh Yên hoặc Hòa Bình"]),
("tuyen-quang","Tuyên Quang",["Tuyên Quang","Hà Giang"],["trung tâm Tuyên Quang","trung tâm Hà Giang"]),
("lao-cai","Lào Cai",["Lào Cai","Yên Bái"],["trung tâm Lào Cai","trung tâm Yên Bái"]),
("lang-son","Lạng Sơn",["Lạng Sơn"],["trung tâm Lạng Sơn"]),
("cao-bang","Cao Bằng",["Cao Bằng"],["trung tâm Cao Bằng"]),
("son-la","Sơn La",["Sơn La"],["trung tâm Sơn La"]),
("dien-bien","Điện Biên",["Điện Biên"],["trung tâm Điện Biên Phủ"]),
("lai-chau","Lai Châu",["Lai Châu"],["trung tâm Lai Châu"])]
assert len(T)==30
NOMAP={"da-nang","khanh-hoa"}
mau=["2 màu","3 màu"]
def prompt(s,n,cu,anh):
    nhieu=len(cu)>1; bd=s not in NOMAP; ds=cu[0] if not nhieu else ', '.join(cu[:-1])+' và '+cu[-1]
    L=[f"Hãy tạo 1 ảnh banner quảng cáo ngang thật ấn tượng, tỉ lệ 1.91:1 (1200×630), làm ảnh đại diện cho trang web lắp mạng internet FPT tại {n}"+(f" (nay gồm cả {' và '.join(cu[1:])})" if nhieu else '')+".","",
    f"Ý TƯỞNG: internet cáp quang tốc độ cao phủ đến các khu dân cư đông đúc của {ds}.",""]
    if len(anh)>1:
        L+=["ẢNH NỀN: dùng 2 ảnh thật đính kèm, giữ đúng cảnh thật:",f"- Bên trái: ảnh {anh[0]}",f"- Bên phải: ảnh {anh[1]}","Cả hai bên cùng ánh sáng ban ngày, cùng tông màu tươi sáng, hòa vào nhau mềm mại ở giữa, không chia ô, không viền ngăn. Phía trên là trời xanh trong."]
    else: L+=[f"ẢNH NỀN: dùng ảnh thật đính kèm ({anh[0]}), giữ đúng cảnh thật, ánh sáng ban ngày, màu tươi sáng. Phía trên là trời xanh trong."]
    L+=[""]
    if bd: L+=["BẢN ĐỒ: dùng đúng hình bản đồ đính kèm, đặt ở giữa, nửa dưới ảnh. Giữ đúng đường ranh giới"+(f", đủ {len(cu)} màu" if nhieu else '')+" và các đảo nếu có. Viền trắng phát sáng, không vẽ lại, không ghi chữ lên bản đồ. Các tia sáng cáp quang cam và xanh tỏa từ bản đồ đến những ngôi nhà hai bên, trên vài mái nhà có biểu tượng Wi-Fi nhỏ."]
    else: L+=["HIỆU ỨNG: các tia sáng cáp quang cam và xanh nối những ngôi nhà với nhau, trên vài mái nhà có biểu tượng Wi-Fi nhỏ. KHÔNG vẽ bản đồ."]
    L+=["","LOGO: dùng đúng file logo FPT đính kèm, đặt ở góc trên bên trái trên nền trắng bo góc. Giữ nguyên hình dáng, màu sắc và chữ, không vẽ lại.","",
    f"CHỮ TRÊN ẢNH (tiếng Việt, đúng từng dấu, chỉ ghi đúng {3 if nhieu else 2} dòng này):",f"- Tiêu đề lớn, nổi bật nhất, màu cam viền trắng: LẮP MẠNG FPT {n.upper()}"]
    if nhieu: L+=["- Dòng nhỏ hơn, màu xanh dương: "+' • '.join(cu)]
    L+=["- Nút màu cam bo tròn, chữ trắng đậm, có biểu tượng điện thoại: 0933 000 870","","Số điện thoại phải đúng từng chữ số và khoảng cách: 0933 000 870","",
    "LƯU Ý: toàn bộ chữ nằm trên nền trời ở nửa trên, rõ khi thu nhỏ trên điện thoại"+(", không bị bản đồ che" if bd else '')+". Logo và chữ cách mép ảnh ít nhất 5%. Bố cục thoáng.","",
    "KHÔNG tự thêm: chữ khác, giá tiền, logo khác. Xóa chữ trên bảng hiệu nếu đọc được."]
    return '\n'.join(L)
E_=html.escape;rows=''
for i,(s,n,cu,anh) in enumerate(T,1):
    if s not in NOMAP:
        r=subprocess.run(['python3','ban-do.py',f'{O}ban-do/{s}.png']+['Thừa Thiên Huế' if x=='Huế' else x for x in cu],capture_output=True,text=True);print(s,r.stdout.strip(),r.stderr[-200:])
    m=f'<img src="ban-do/{s}.png" loading="lazy" alt="Bản đồ {n}">' if s not in NOMAP else '<div class="no">Không dùng bản đồ</div>'
    f='logo-fpt.png'+(f' + ban-do/{s}.png' if s not in NOMAP else '')
    rows+=f'<section><div class="m">{m}</div><div class="c"><h2>{i}. {n}</h2><p><b>Ảnh thật cần tìm:</b> {E_(" · ".join(anh))}</p><p><b>Đính kèm:</b> {f} + ảnh thật</p><p><b>Lưu tên:</b> <code>{s}.png</code></p><button>Sao chép prompt</button><details><summary>Xem prompt</summary><pre>{E_(prompt(s,n,cu,anh))}</pre></details></div></section>'
open(O+'prompt-cac-tinh.html','w').write('''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Prompt ảnh các tỉnh</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#1b2540}section{display:flex;gap:20px;border-top:1px solid #d5dbe8;padding:18px 0}.m{width:130px;flex:none}.m img{width:130px;height:130px;object-fit:contain}.no{color:#667;font-size:14px}.c{flex:1;min-width:0}h2{margin:0 0 6px;font-size:20px}p{margin:3px 0}button{margin:10px 0 6px;padding:9px 18px;border:0;border-radius:8px;background:#e65300;color:#fff;font:600 15px system-ui;cursor:pointer}button.ok{background:#1b7f3b}pre{white-space:pre-wrap;background:#f3f5fa;padding:12px;border-radius:8px;font:14px/1.5 system-ui}</style><h1>Prompt ảnh 30 tỉnh còn lại</h1><p>Ảnh làm xong lưu vào thư mục <b>anh-chatgpt</b>, đặt đúng tên ghi ở từng tỉnh.</p>'''+rows+'''<script>document.addEventListener('click',function(e){var b=e.target;if(b.tagName!=='BUTTON')return;var p=b.parentNode.querySelector('pre').textContent,t=document.createElement('textarea');t.value=p;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove();b.textContent='Đã sao chép';b.className='ok'})</script></html>''')
