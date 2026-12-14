#!/usr/bin/env python3
# Trang chu: khoi Combo cop284 (tch-combo) viet tay, khong co trong repo -> chi gan khoi KM vao cuoi module.
#   python3 tools/km-trang-chu.py -> modules/trang-chu/km-combo_cop284.html
# Dan: light-tools __kmPut('cop284','modules/trang-chu/km-combo_cop284.html',SHA) tai EditViewLight?url= (thay khoi KM cu neu co).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import km
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = km.khoi('N12')
f = os.path.join(R, 'modules', 'trang-chu', 'km-combo_cop284.html')
open(f, 'w', encoding='utf-8').write(out)
print(os.path.relpath(f, R), len(out.encode('utf-8')))
