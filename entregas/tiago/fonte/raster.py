import json, math, random, sys
sys.path.insert(0,'.')
import motifs
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
GOLD='#e0b24a'
def leaf(x,y,ang,L,rr,sw=.32):
    w=L*.36
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang:.1f})"><path d="M0,0 Q{L/2:.2f},{-w:.2f} {L:.2f},0 Q{L/2:.2f},{w:.2f} 0,0Z" fill="none" stroke="{GOLD}" stroke-width="{sw}" stroke-linejoin="round" opacity=".95"/>'
            f'<path d="M0,0 L{L*.9:.2f},0" stroke="{GOLD}" stroke-width="{sw*.7:.2f}" opacity=".8"/></g>')
def art(n,w=210,h=84):
    rr=random.Random(n*17+9); out=[]
    def branch(x,y,ang,L,wd,d,leaves=True,col=GOLD,op=.95,jit=34):
        a=math.radians(ang); x2=x+math.cos(a)*L; y2=y-math.sin(a)*L
        bend=rr.uniform(-.2,.2)*L; cx=(x+x2)/2+math.sin(a)*bend; cy=(y+y2)/2+math.cos(a)*bend
        out.append(f'<path d="M{x:.1f},{y:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="{max(wd,.28):.2f}" stroke-linecap="round" opacity="{op}"/>')
        if leaves and d<=2 and rr.random()<.8:
            out.append(leaf(x+(x2-x)*.55,y+(y2-y)*.55,ang+rr.choice([-1,1])*rr.uniform(35,70),rr.uniform(3.6,5.2),rr))
        if d<=0:
            if leaves:
                out.append(leaf(x2,y2,ang+rr.uniform(-25,25),rr.uniform(4,6),rr))
                if rr.random()<.6: out.append(leaf(x2,y2,ang+rr.uniform(-80,80),rr.uniform(3,4.5),rr))
            return
        for k in range(rr.choice([2,2,3])):
            branch(x2,y2,ang+rr.uniform(-jit,jit),L*rr.uniform(.62,.78),wd*.7,d-1,leaves,col,op,jit)
    # arvore grande a direita, raizes ao longo da base
    bx=150+rr.uniform(-8,14); by=h-12
    branch(bx,by,90+rr.uniform(-10,10),19,1.5,5)
    branch(bx-4,by+1,90+rr.uniform(15,40),15,1.0,4)
    for k in range(9):
        a=rr.choice([-1,1])*rr.uniform(10,80)
        branch(bx+rr.uniform(-4,4),by,-90+a if False else -90+a,11*rr.uniform(.8,1.3),.9,4,False,GOLD,.8)
    # raizes longas e elegantes, abrindo para a esquerda e para baixo
    def root(x,y,ang,L,wd,d):
        a=math.radians(ang); x2=x+math.cos(a)*L; y2=y-math.sin(a)*L
        cx=(x+x2)/2+math.sin(a)*L*.18*rr.choice([-1,1]); cy=(y+y2)/2+math.cos(a)*L*.18*rr.choice([-1,1])
        out.append(f'<path d="M{x:.1f},{y:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{GOLD}" stroke-width="{max(wd,.28):.2f}" stroke-linecap="round" opacity=".85"/>')
        if d<=0: return
        root(x2,y2,ang+rr.uniform(-12,12),L*.78,wd*.78,d-1)
        if rr.random()<.7: root(x+(x2-x)*.6,y+(y2-y)*.6,ang+rr.choice([-1,1])*rr.uniform(28,50),L*.5,wd*.6,d-1)
    for k in range(5):
        root(bx+rr.uniform(-3,3),by+rr.uniform(0,2),180+rr.uniform(8,34),rr.uniform(22,34),.8,3)
    for k in range(3):
        root(bx+rr.uniform(-3,3),by+rr.uniform(0,2),rr.uniform(-34,-8),rr.uniform(16,26),.7,3)
    # ramo no canto superior esquerdo
    branch(-2,rr.uniform(40,48),rr.uniform(-4,12),rr.uniform(22,28),.9,4,True,GOLD,.95,18)
    return ''.join(out)
def band_svg(n,w=210,h=84):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none"><defs>'
      f'<linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b3512"/><stop offset=".5" stop-color="#5e2d0f"/><stop offset="1" stop-color="#4a2208"/></linearGradient>'
      f'<filter id="nz" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{n}"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .22 0"/></filter></defs>'
      f'<rect width="{w}" height="{h}" fill="url(#lg)"/><rect width="{w}" height="{h}" filter="url(#nz)"/>{art(n)}'
      f'<rect y="{h-.9}" width="{w}" height=".9" fill="{GOLD}" opacity=".9"/></svg>')
items=[]
for name,fn in motifs.MOTIFS.items(): items.append(('m_'+name,'<html><body style="margin:0;background:transparent"><div style="width:400px;height:600px">'+fn()+'</div></body></html>',400,600,True))
for n in list(range(1,32))+[40,41]:
    mot=motifs.DAYMAP[n]
    items.append(('band_%d'%n,'<html><body style="margin:0;background:#f7f1e1"><div style="position:relative;width:210mm;height:84mm;overflow:hidden">'+band_svg(n)+'</div></body></html>',1260,504,False))
json.dump(items,open(W+'raster_items.json','w'))
