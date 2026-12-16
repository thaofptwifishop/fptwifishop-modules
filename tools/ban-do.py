# Ban do ranh gioi tinh (tinh cu) lam anh dinh kem cho ChatGPT. Can: pip install shapely playwright
# curl -sL -o full.json https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/main/releaseData/gbOpen/VNM/ADM1/geoBoundaries-VNM-ADM1.geojson
# python3 ban-do.py ra.png "Cần Thơ" "Sóc Trăng" "Hậu Giang"
import json,math,sys
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
from playwright.sync_api import sync_playwright as Q
out,names=sys.argv[1],sys.argv[2:]
d=json.load(open('full.json'));F={f['properties']['shapeName']:shape(f['geometry']).buffer(0) for f in d['features']}
miss=[n for n in names if n not in F]
if miss:sys.exit(f'{miss} / {sorted(F)}')
G=[F[n] for n in names]
U=unary_union([g.buffer(.004) for g in G]).buffer(-.004)
m=max(p.area for p in getattr(U,'geoms',[U]))
U=unary_union([p for p in getattr(U,'geoms',[U]) if p.area>m*.01])
G=[unary_union([p for p in getattr(g,'geoms',[g]) if p.intersects(U) and p.area>m*.002]).simplify(.003) for g in G]; U=U.simplify(.003)
ps=[Polygon(p.exterior) for p in getattr(U,'geoms',[U])];print(len(ps),[round(p.area*12100) for p in ps])
x0,y0,x1,y1=U.bounds;c=math.cos(math.radians((y0+y1)/2));S=1080/max((x1-x0)*c,y1-y0)
P=lambda gs:' '.join('M'+' L'.join(f'{60+(x-x0)*c*S:.1f},{60+(y1-y)*S:.1f}' for x,y in p.exterior.coords)+'Z' for g in gs for p in getattr(g,'geoms',[g]))
w=(x1-x0)*c*S+120;h=(y1-y0)*S+120;C=['#1565d8','#f58220','#23a94b']
s=f'<path d="{P(ps)}" fill="{C[0]}"/>'+''.join(f'<path d="{P([g])}" fill="{C[i]}"/>' for i,g in enumerate(G))+f'<path d="{P(ps)}" fill="none" stroke="#0b2f8f" stroke-width="7" stroke-linejoin="round"/>'
open('m.html','w').write(f'<body style="margin:0;background:#fff"><svg width={w:.0f} height={h:.0f}>{s}</svg>')
with Q() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=round(w),height=round(h)));g.goto('file://'+__import__('os').path.abspath('m.html'));g.screenshot(path=out)
