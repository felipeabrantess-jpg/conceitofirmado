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
    rr=random.Random(n*31+7); quads=[]; glow=[]
    def fade(x): return max(0.0,min(1.0,(x-34)/70.0))
    def root(x,y,ang,N,w0,depth,bias):
        pts=[(x,y)]; a=ang; s=2.1
        for k in range(N):
            a+=rr.uniform(-9,9)+(bias-a)*0.035
            x+=math.cos(math.radians(a))*s; y-=math.sin(math.radians(a))*s; pts.append((x,y))
        branch_at=set(rr.sample(range(5,N-2),min(max(2,N//9),N-8))) if N>14 else set()
        for k in range(len(pts)-1):
            t=k/max(1,N); wd=max(.14,w0*(1-t)**.85)
            (xa,ya),(xb,yb)=pts[k],pts[k+1]; dx,dy=xb-xa,yb-ya; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
            t2=(k+1)/max(1,N); wd2=max(.12,w0*(1-t2)**.85)
            op=fade(xa)*(0.95-0.1*depth)
            if op>.03:
                shade=['#d49a2e','#e3ad45','#efc062','#f4cf7c'][min(depth,3)]
                quads.append(f'<polygon points="{xa+nx*wd/2:.2f},{ya+ny*wd/2:.2f} {xb+nx*wd2/2:.2f},{yb+ny*wd2/2:.2f} {xb-nx*wd2/2:.2f},{yb-ny*wd2/2:.2f} {xa-nx*wd/2:.2f},{ya-ny*wd/2:.2f}" fill="{shade}" opacity="{op:.2f}"/>')
                if wd>.5: glow.append(f'<line x1="{xa:.2f}" y1="{ya:.2f}" x2="{xb:.2f}" y2="{yb:.2f}" stroke="#e3ad45" stroke-width="{wd*2.4:.2f}" stroke-linecap="round" opacity="{op*.35:.2f}"/>')
            if k in branch_at and depth<4:
                root(xa,ya,a+rr.choice([-1,1])*rr.uniform(24,62),int(N*rr.uniform(.45,.7)),w0*rr.uniform(.4,.6)*(1-t),depth+1,bias)
    # raizes principais entrando pela direita, de cima, do meio e de baixo
    for (x0,y0,ang,N,wd,bias) in [(216,rr.uniform(8,20),rr.uniform(196,212),64,2.5,215),(216,rr.uniform(34,50),rr.uniform(176,190),70,3.0,185),(214,rr.uniform(66,80),rr.uniform(150,168),62,2.6,160),(186+rr.uniform(-6,6),90,rr.uniform(110,130),52,2.2,160),(160+rr.uniform(-8,8),-6,rr.uniform(240,255),48,2.0,205)]:
        root(x0,y0,ang,N,wd,0,bias)
    dots=''.join(f'<circle cx="{rr.uniform(70,208):.1f}" cy="{rr.uniform(4,80):.1f}" r="{rr.uniform(.25,.55):.2f}" fill="#f0c968" opacity="{rr.uniform(.35,.8):.2f}"/>' for _ in range(34))
    return '<g filter="url(#gl)">'+''.join(glow)+'</g>'+''.join(quads)+dots
def band_svg(n,w=210,h=84):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none"><defs>'
      f'<linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b3512"/><stop offset=".5" stop-color="#5e2d0f"/><stop offset="1" stop-color="#4a2208"/></linearGradient>'
      f'<filter id="gl" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="1.1"/></filter><filter id="nz" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{n}"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .22 0"/></filter></defs>'
      f'<rect width="{w}" height="{h}" fill="url(#lg)"/><rect width="{w}" height="{h}" filter="url(#nz)"/>{art(n)}'
      f'<rect y="{h-.9}" width="{w}" height=".9" fill="{GOLD}" opacity=".9"/></svg>')
items=[]
for name,fn in motifs.MOTIFS.items(): items.append(('m_'+name,'<html><body style="margin:0;background:transparent"><div style="width:400px;height:600px">'+fn()+'</div></body></html>',400,600,True))
for n in list(range(1,32))+[40,41]:
    mot=motifs.DAYMAP[n]
    items.append(('band_%d'%n,'<html><body style="margin:0;background:#f7f1e1"><div style="position:relative;width:210mm;height:84mm;overflow:hidden">'+band_svg(n)+'</div></body></html>',1260,504,False))
json.dump(items,open(W+'raster_items.json','w'))
