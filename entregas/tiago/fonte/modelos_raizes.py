import math, random, json
GOLD=['#c98d2a','#d9a441','#e8bd55','#f2d07f']
def taper(pts,w0,w1=.12):
    n=len(pts)-1; L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,n)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
        w=max(w1,w0*(1-i/n)**.9)/2; nx,ny=-dy/d*w,dx/d*w
        L.append((x+nx,y+ny)); R.append((x-nx,y-ny))
    return L+R[::-1]
def curve(x,y,ang,length,sway,rng,step=1.6,grav=.0):
    pts=[(x,y)]; a=math.radians(ang); N=max(3,int(length/step)); ph=rng.uniform(0,6.28)
    for k in range(N):
        a+=math.radians(sway*math.sin(ph+k*.28)*.35+rng.uniform(-2,2)); 
        if grav: a+=(math.radians(-90)-a)*grav*(0 if False else 1)
        x+=math.cos(a)*step; y-=math.sin(a)*step; pts.append((x,y))
    return pts,math.degrees(a)
def root(out,x,y,ang,length,w,depth,rng,side=1,col0=0,grav=.02,spread=(38,58)):
    pts,endang=curve(x,y,ang,length,10,rng,grav=grav)
    out.append((taper(pts,w),GOLD[min(depth+col0,3)],.95-.07*depth))
    if depth>=3: return
    k=len(pts); nb=[.2,.38,.55,.72][: (4 if depth==0 else 3 if depth==1 else 2)]
    s=side
    for f in nb:
        i=int(f*k); px,py=pts[i]; ax=math.degrees(math.atan2(-(pts[min(i+1,k-1)][1]-pts[i-1][1]),pts[min(i+1,k-1)][0]-pts[i-1][0]))
        na=ax+s*rng.uniform(*spread); s=-s
        root(out,px,py,na,length*rng.uniform(.5,.64)*(1-f*.45),w*.5*(1-f*.3),depth+1,rng,s,col0,grav+.012,spread)
def svgpoly(polys,defs=''):
    return ''.join(f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in p)}" fill="{c}" opacity="{o:.2f}"/>' for p,c,o in polys)
def leaf(x,y,ang,L,col='#e0b24a',sw=.3):
    w=L*.36
    return f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang:.1f})"><path d="M0,0 Q{L/2:.2f},{-w:.2f} {L:.2f},0 Q{L/2:.2f},{w:.2f} 0,0Z" fill="none" stroke="{col}" stroke-width="{sw}"/><path d="M0,0 L{L*.9:.2f},0" stroke="{col}" stroke-width="{sw*.7:.2f}" opacity=".8"/></g>'
def leather(w,h,seed=1): return (f'<defs><linearGradient id="lg{seed}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b3512"/><stop offset=".5" stop-color="#5e2d0f"/><stop offset="1" stop-color="#4a2208"/></linearGradient><filter id="nz{seed}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .2 0"/></filter></defs><rect width="{w}" height="{h}" fill="url(#lg{seed})"/><rect width="{w}" height="{h}" filter="url(#nz{seed})"/>')
# ---- Modelo A: raizes descendo do topo (sistema radicular botanico)
def modelA(w=210,h=84,seed=3):
    rng=random.Random(seed); out=[]
    bx=150
    # base do tronco (alargada) no topo
    out.append((taper([(bx,-4),(bx+.5,10),(bx,20)],17,5),GOLD[1],.95))
    for ang,len_,wd,side in [(-90,50,3.6,1),(-60,52,3.0,-1),(-120,50,3.0,1),(-38,44,2.4,-1),(-142,42,2.4,1),(-78,38,2.2,-1),(-104,36,2.2,1)]:
        root(out,bx+rng.uniform(-4,4),8,ang,len_,wd,0,rng,side,grav=.015)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none">{leather(w,h,1)}{svgpoly(out)}<rect y="{h-.9}" width="{w}" height=".9" fill="#e0b24a"/></svg>'
# ---- Modelo B: galhos e raizes espelhados em torno de uma linha
def modelB(w=210,h=84,seed=5):
    rng=random.Random(seed); out=[]; hz=h*.52; bx=140
    up=[]
    out.append((taper([(bx,hz+7),(bx,hz-3),(bx,hz-14)],8,3.2),GOLD[1],.95))
    for ang,len_,wd,side in [(90,34,2.6,1),(62,30,2.1,-1),(118,30,2.1,1),(40,24,1.7,-1),(140,24,1.7,1)]:
        root(up,bx,hz-6,ang,len_,wd,0,rng,side,grav=-.004,spread=(26,42))
    out+=up
    dn=[]
    for ang,len_,wd,side in [(-90,30,2.6,1),(-62,29,2.1,-1),(-118,29,2.1,1),(-40,24,1.7,-1),(-140,24,1.7,1)]:
        root(dn,bx,hz+4,ang,len_,wd,0,rng,side,grav=.012,spread=(26,42))
    out+=dn
    hzl=f'<path d="M0,{hz} L{w},{hz}" stroke="#e0b24a" stroke-width=".35" opacity=".6"/><path d="M{bx-62},{hz} L{bx+62},{hz}" stroke="#e0b24a" stroke-width=".7"/>'
    leaves=''.join(leaf(bx+rng.uniform(-26,26),hz-rng.uniform(14,38),rng.uniform(40,140),rng.uniform(3,4.6)) for _ in range(16))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none">{leather(w,h,2)}{hzl}{svgpoly(out)}{leaves}<rect y="{h-.9}" width="{w}" height=".9" fill="#e0b24a"/></svg>'
# ---- Modelo C: raizes amplas e limpas, abrindo para os dois lados
def modelC(w=210,h=84,seed=9):
    rng=random.Random(seed); out=[]; bx=118
    out.append((taper([(bx,-4),(bx,10),(bx,24)],20,6),GOLD[1],.95))
    specs=[(-20,70,3.2,1),(-45,62,3.0,-1),(-72,52,2.8,1),(-100,48,2.8,-1),(-128,56,3.0,1),(-155,64,3.2,-1),(-170,60,2.6,1),(-8,58,2.6,-1)]
    for ang,L,wd,s_ in specs:
        pts,endang=curve(bx+rng.uniform(-5,5),10,ang,L,9,rng,grav=.012)
        out.append((taper(pts,wd),GOLD[1],.95))
        for f,side in [(.35,s_),(.62,-s_)]:
            i=int(f*len(pts)); px,py=pts[i]; ax=math.degrees(math.atan2(-(pts[i+1][1]-pts[i-1][1]),pts[i+1][0]-pts[i-1][0]))
            p2,_=curve(px,py,ax+side*rng.uniform(34,52),L*.42,8,rng,grav=.012); out.append((taper(p2,wd*.5),GOLD[2],.92))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none">{leather(w,h,3)}{svgpoly(out)}<rect y="{h-.9}" width="{w}" height=".9" fill="#e0b24a"/></svg>'
# laterais (ouro sobre creme), 40x56mm
def lat(which,seed):
    rng=random.Random(seed); out=[]; w,h=40,56
    if which=='A':
        out.append((taper([(20,-2),(20,6),(20,13)],9,3),GOLD[0],.95))
        for ang,L,wd,s in [(-90,40,2.2,1),(-62,34,1.9,-1),(-118,34,1.9,1),(-40,26,1.5,-1),(-140,26,1.5,1)]:
            root(out,20+rng.uniform(-2,2),6,ang,L,wd,0,rng,s,col0=0)
        inner=svgpoly(out)
    elif which=='B':
        hz=26; out.append((taper([(20,hz+4),(20,hz-4),(20,hz-9)],4.5,1.8),GOLD[0],.95))
        for ang,L,wd,s in [(90,20,1.6,1),(60,17,1.3,-1),(120,17,1.3,1)]: root(out,20,hz-5,ang,L,wd,0,rng,s,col0=0,grav=-.004,spread=(26,40))
        for ang,L,wd,s in [(-90,19,1.6,1),(-62,17,1.3,-1),(-118,17,1.3,1),(-40,14,1.1,-1),(-140,14,1.1,1)]: root(out,20,hz+2,ang,L,wd,0,rng,s,col0=0,grav=.012,spread=(26,40))
        inner=f'<path d="M4,{hz} L36,{hz}" stroke="#b07a22" stroke-width=".4"/>'+svgpoly(out)+''.join(leaf(20+rng.uniform(-10,10),hz-rng.uniform(9,22),rng.uniform(40,140),rng.uniform(2.4,3.4),'#b07a22') for _ in range(7))
    else:
        out.append((taper([(20,-2),(20,7),(20,14)],11,4),GOLD[0],.95))
        for ang,L,wd,s_ in [(-18,26,2.0,1),(-45,30,2.0,-1),(-72,34,2.2,1),(-108,34,2.2,-1),(-135,30,2.0,1),(-162,26,2.0,-1)]:
            pts,_=curve(20,7,ang,L,8,rng,grav=.012); out.append((taper(pts,wd),GOLD[0],.95))
            i=int(.5*len(pts)); px,py=pts[i]; ax=math.degrees(math.atan2(-(pts[i+1][1]-pts[i-1][1]),pts[i+1][0]-pts[i-1][0]))
            p2,_=curve(px,py,ax+s_*42,L*.4,7,rng,grav=.012); out.append((taper(p2,wd*.5),GOLD[1],.9))
        inner=svgpoly(out)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*4}" height="{h*4}">{inner}</svg>'
cards=[('A','Modelo A — Sistema radicular','Raízes descendo do topo, com a raiz principal e as laterais afinando, como numa ilustração botânica.'),('B','Modelo B — Galhos e raízes espelhados','Galhos em cima e raízes embaixo da mesma linha, o emblema clássico da árvore.'),('C','Modelo C — Raízes amplas','Raízes largas e limpas, abrindo para os dois lados a partir da base, sem emaranhado.')]
fb={'A':modelA,'B':modelB,'C':modelC}
html='<html><head><style>.bd svg{width:100%;height:100%;display:block}</style></head><body style="margin:0;background:#f7f1e1;font-family:sans-serif;width:1500px"><div style="padding:24px 30px">'
for k,t,d in cards:
    html+=f'<div style="margin-bottom:34px"><div style="font:600 20px Georgia;color:#5a2a0e;margin-bottom:4px">{t}</div><div style="font:15px Georgia;color:#6b5438;margin-bottom:12px">{d}</div><div style="display:flex;gap:26px;align-items:flex-start"><div class="bd" style="width:1000px;height:400px;box-shadow:0 4px 14px rgba(0,0,0,.25)">{fb[k]()}</div><div style="width:200px;height:290px;background:#fbf6e8;border:1px solid #e6d9b6;display:flex;align-items:center;justify-content:center">{lat(k,11)}</div></div></div>'
html+='</div></body></html>'
open('modelos.html','w').write(html)
