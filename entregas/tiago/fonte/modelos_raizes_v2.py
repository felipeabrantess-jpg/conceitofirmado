import math, random
def taper(pts,w0,w1=.1):
    n=len(pts)-1; L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,n)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
        w=max(w1,w0*(1-i/n)**.85)/2; nx,ny=-dy/d*w,dx/d*w
        L.append((x+nx,y+ny)); R.append((x-nx,y-ny))
    return L+R[::-1]
def path(x,y,ang,length,rng,sway=14,drift=0,step=1.4):
    pts=[(x,y)]; N=max(4,int(length/step)); ph=rng.uniform(0,6.28); f=rng.uniform(.9,1.6)
    for k in range(N):
        t=k/N; a=math.radians(ang+sway*math.sin(ph+f*6.28*t)+drift*t)
        x+=math.cos(a)*step; y-=math.sin(a)*step; pts.append((x,y))
    return pts
def tang(pts,i):
    a=pts[max(i-1,0)]; b=pts[min(i+1,len(pts)-1)]; return math.degrees(math.atan2(-(b[1]-a[1]),b[0]-a[0]))
def system(out,x,y,ang,L,w,rng,depth=0,layer=0,maxd=3,down=True):
    pts=path(x,y,ang,L,rng,drift=rng.uniform(-18,18))
    shade=['#e8bd55','#d9a441','#c98d2a'][min(layer,2)]
    out.append((taper(pts,w),shade,[.98,.7,.42][min(layer,2)]*(1-.1*depth)))
    if depth>=maxd: return
    k=len(pts); fr=[.16,.3,.45,.6,.76] if depth==0 else [.3,.55,.8]
    s=rng.choice([-1,1])
    for f in fr:
        i=int(f*k); px,py=pts[i]; ta=tang(pts,i)
        na=ta+s*rng.uniform(34,56); s=-s
        # laterais tendem a descer: puxa o angulo para baixo
        if down: na+=(-90-na)*0.12
        system(out,px,py,na,L*rng.uniform(.42,.6)*(1-f*.4),w*.46*(1-f*.3),rng,depth+1,layer,maxd,down)
def glowdefs(i): return f'<defs><linearGradient id="lg{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b3512"/><stop offset=".5" stop-color="#5a2b0e"/><stop offset="1" stop-color="#43200a"/></linearGradient><radialGradient id="rg{i}" cx=".62" cy=".42" r=".6"><stop offset="0" stop-color="#c98d2a" stop-opacity=".55"/><stop offset=".6" stop-color="#8a5018" stop-opacity=".18"/><stop offset="1" stop-color="#43200a" stop-opacity="0"/></radialGradient><filter id="nz{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{i}"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .2 0"/></filter><filter id="bl{i}"><feGaussianBlur stdDeviation="0.9"/></filter></defs>'
def poly(out): return ''.join(f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in p)}" fill="{c}" opacity="{o:.2f}"/>' for p,c,o in out)
def dots(rng,w,h,n=60): return ''.join(f'<circle cx="{rng.uniform(0,w):.1f}" cy="{rng.uniform(0,h):.1f}" r="{rng.uniform(.2,.5):.2f}" fill="#f0c968" opacity="{rng.uniform(.3,.8):.2f}"/>' for _ in range(n))
def band1(w=210,h=84,seed=4):
    """Raizes em profundidade: varias bases ao longo do topo, tres camadas, preenche toda a faixa"""
    rng=random.Random(seed); back=[];mid=[];front=[]
    for layer,store,nb,sc,wd in [(2,back,9,.8,1.5),(1,mid,7,.95,2.1),(0,front,5,1.1,3.0)]:
        for k in range(nb):
            x=(k+.5)*w/nb+rng.uniform(-6,6); system(store,x,-3,rng.uniform(-100,-80),h*rng.uniform(.8,1.0)*sc,wd*rng.uniform(.85,1.15),rng,0,layer)
    # raizes laterais a partir das bordas
    for yy in (18,44,68):
        system(mid,w+3,yy,rng.uniform(172,188),70,2.0,rng,0,1)
        system(mid,-3,yy+rng.uniform(-6,6),rng.uniform(-8,8),60,1.8,rng,0,1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="none">{glowdefs(1)}<rect width="{w}" height="{h}" fill="url(#lg1)"/><rect width="{w}" height="{h}" fill="url(#rg1)"/><rect width="{w}" height="{h}" filter="url(#nz1)"/>'
            f'<g filter="url(#bl1)">{poly(back)}</g>{poly(mid)}{poly(front)}{dots(rng,w,h)}<rect y="{h-.9}" width="{w}" height=".9" fill="#e0b24a"/></svg>')
def band2(w=210,h=84,seed=8):
    """Raizes em fluxo: poucas raizes grandes cruzando a faixa em diagonal, com ramificacoes organizadas"""
    rng=random.Random(seed); back=[];mid=[];front=[]
    for layer,store,specs in [(2,back,[(10,-3,-70,84),(60,-3,-80,84),(120,-3,-95,84),(176,-3,-105,84)]),(1,mid,[(-3,10,-18,150),(-3,48,-30,140),(215,24,198,150),(215,62,205,140)]),(0,front,[(30,-3,-62,100),(92,-3,-84,96),(150,-3,-108,98),(196,-3,-124,92),(-3,30,-24,130),(215,44,200,132)])]:
        for (x,y,a,L) in specs:
            system(store,x,y,a,L,3.0 if layer==0 else 2.2,rng,0,layer,3)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="none">{glowdefs(2)}<rect width="{w}" height="{h}" fill="url(#lg2)"/><rect width="{w}" height="{h}" fill="url(#rg2)"/><rect width="{w}" height="{h}" filter="url(#nz2)"/>'
            f'<g filter="url(#bl2)">{poly(back)}</g>{poly(mid)}{poly(front)}{dots(rng,w,h,50)}<rect y="{h-.9}" width="{w}" height=".9" fill="#e0b24a"/></svg>')
def lateral(seed=3,w=17,h=130):
    rng=random.Random(seed); out=[]
    system(out,-2,-3,-78,h*.55,2.4,rng,0,0,3)
    system(out,w*.7,-3,-98,h*.5,1.9,rng,0,1,3)
    system(out,w*.3,h*.38,-70,h*.5,1.7,rng,0,0,3)
    system(out,-2,h*.62,-60,h*.38,1.5,rng,0,1,3)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%">{poly(out)}</svg>'
def pagemock(side='right'):
    lines=''.join(f'<div style="height:5px;background:#d9cfb7;margin:8px 0;width:{rn}%"></div>' for rn in [100,96,100,92,100,98,100,94,100,100,90,100,97,100,95,100,100,92,100,96,100,100,94,100,98,100,91,100,100,96,100,93])
    sv=lateral()
    pos='right:0' if side=='right' else 'left:0'
    return f'<div style="position:relative;width:260px;height:368px;background:#f7f1e1;box-shadow:0 3px 10px rgba(0,0,0,.25);overflow:hidden"><div style="position:absolute;left:23px;right:23px;top:30px">{lines}</div><div style="position:absolute;{pos};top:0;width:21px;height:160px">{sv}</div></div>'
html='<html><head><style>.bd svg{width:100%;height:100%;display:block}</style></head><body style="margin:0;background:#f7f1e1;width:1500px"><div style="padding:24px 30px;font-family:Georgia">'
for t,d,fn in [('Modelo 1 — Raízes em profundidade','Raízes que preenchem toda a faixa, em três camadas (fundo desfocado, meio e frente) e com luz dourada atrás, para dar profundidade.',band1),('Modelo 2 — Raízes em fluxo','Poucas raízes grandes e bem desenhadas atravessando a faixa, com ramificações organizadas e luz dourada ao fundo.',band2)]:
    html+=f'<div style="margin-bottom:36px"><div style="font:600 21px Georgia;color:#5a2a0e">{t}</div><div style="font:15px Georgia;color:#6b5438;margin:4px 0 12px">{d}</div><div style="display:flex;gap:26px;align-items:flex-start"><div class="bd" style="position:relative;width:1000px;height:400px;box-shadow:0 4px 14px rgba(0,0,0,.3)">{fn()}<div style="position:absolute;left:86px;top:62px;font:500 12px Arial;letter-spacing:4px;color:#e3c27a">ENRAIZADOS</div><div style="position:absolute;left:86px;top:232px;font:76px Georgia;color:#f6e6b4">01</div></div>'
    html+=f'<div style="display:flex;gap:16px">{pagemock("right")}{pagemock("left")}</div></div></div>'
html+='</div></body></html>'
open('modelos2.html','w').write(html)
