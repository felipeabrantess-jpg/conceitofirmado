import random, sys
sys.path.insert(0,'.')
import roots2 as R
W,H=210,84
def svg(n):
    rng=random.Random(n*17+3); back=[];mid=[];front=[]
    for store,nb,sc,wd,layer in [(back,7,1.0,3.4,2),(mid,5,1.15,5.2,1),(front,4,1.3,8.0,0)]:
        for k in range(nb):
            x=(k+.5)*W/nb+rng.uniform(-7,7); R.system(store,x,-3,rng.uniform(-104,-76),H*rng.uniform(.8,1.0)*sc,wd*rng.uniform(.85,1.15),rng,0,layer)
    for yy in (20,48,70):
        R.system(mid,W+3,yy,rng.uniform(172,188),75,3.6,rng,0,1); R.system(mid,-3,yy+rng.uniform(-6,6),rng.uniform(-8,8),65,3.2,rng,0,1)
    def col(p,c): return R.poly(p).replace('#e8bd55',c[0]).replace('#d9a441',c[1]).replace('#c98d2a',c[2])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="1260" height="504" preserveAspectRatio="none"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8efd8"/><stop offset="1" stop-color="#eedcb0"/></linearGradient><radialGradient id="r" cx=".3" cy=".6" r=".6"><stop offset="0" stop-color="#fff8e6" stop-opacity=".9"/><stop offset="1" stop-color="#fff8e6" stop-opacity="0"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#g)"/><rect width="{W}" height="{H}" fill="url(#r)"/>'
        +col(back,('#d8bf8a','#d8bf8a','#d8bf8a'))+col(mid,('#c9a45e','#c9a45e','#c9a45e'))+col(front,('#a9772c','#a9772c','#a9772c'))+f'<rect y="{H-.9}" width="{W}" height=".9" fill="#c9953a"/></svg>')
items=list(range(1,32))+[40,41]
import os
os.makedirs('lb',exist_ok=True)
for n in items: open(f'lb/b{n}.svg','w').write(svg(n))
open('lb/items.json','w').write(str(items))
