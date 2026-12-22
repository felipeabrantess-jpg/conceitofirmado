import json, math, random, sys
sys.path.insert(0,'.')
import motifs
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
def hills(n,w=210,h=84):
    r=random.Random(n*7+3); out=''
    for layer,(base,amp,op,col) in enumerate([(52,7,.10,'#7a4a1e'),(60,8,.17,'#7a4a1e'),(69,7,.28,'#4a2208')]):
        ph=r.uniform(0,6); f=r.uniform(.03,.06)
        pts=[(x,base+amp*math.sin(f*x*3+ph+layer)+amp*.5*math.sin(f*x*7+ph*2)) for x in range(0,w+1,3)]
        out+=f'<path d="M0,{h} L'+' L'.join(f'{x},{y:.1f}' for x,y in pts)+f' L{w},{h} Z" fill="{col}" opacity="{op}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none"><defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecd9a2"/><stop offset=".75" stop-color="#f3e8c8"/><stop offset="1" stop-color="#f7f1e1"/></linearGradient><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f1e1" stop-opacity="0"/><stop offset="1" stop-color="#f7f1e1"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#bg)"/>{out}{tree(n)}<rect y="{h*.86:.0f}" width="{w}" height="{h*.14:.0f}" fill="url(#fd)"/></svg>'

def tree(n,w=210,h=84):
    rr=random.Random(n*13+5); out=[]
    bx=96+rr.uniform(-12,16); by=h-19
    def branch(x,y,ang,L,wd,d,col,op,leaf=True):
        a=math.radians(ang); x2=x+math.cos(a)*L; y2=y-math.sin(a)*L
        bend=rr.uniform(-.18,.18)*L; cx=(x+x2)/2+math.sin(a)*bend; cy=(y+y2)/2+math.cos(a)*bend
        out.append(f'<path d="M{x:.1f},{y:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="{wd:.2f}" stroke-linecap="round" opacity="{op}"/>')
        if d<=0:
            if leaf:
                for k in range(rr.randint(1,2)):
                    la=ang+rr.uniform(-70,70); lx=x2+math.cos(math.radians(la))*1.6; ly=y2-math.sin(math.radians(la))*1.6
                    out.append(f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="1.7" ry="0.8" transform="rotate({-la:.0f} {lx:.1f} {ly:.1f})" fill="#c9953a" opacity=".85"/>')
            return
        for k in range(rr.choice([2,2,3])):
            na=ang+rr.uniform(-38,38)
            branch(x2,y2,na,L*rr.uniform(.62,.78),wd*.68,d-1,col,op,leaf)
    # tronco e galhos
    branch(bx,by,90+rr.uniform(-6,6),17,2.8,5,'#5a2a0e',.7)
    # raizes (abrem para baixo e para os lados)
    for k in range(11):
        a=rr.choice([-1,1])*rr.uniform(8,78)
        ang=-90+a+ (0)
        branch(bx+rr.uniform(-2,2),by-1,ang,9*rr.uniform(.8,1.25),1.9,4,'#6a3a14',.78,leaf=False)
    return ''.join(out)
items=[]
for name,fn in motifs.MOTIFS.items(): items.append(('m_'+name,'<html><body style="margin:0;background:transparent"><div style="width:400px;height:600px">'+fn()+'</div></body></html>',400,600,True))
for n in list(range(1,32))+[40,41]:
    mot=motifs.DAYMAP[n]
    items.append(('band_%d'%n,'<html><body style="margin:0;background:#f7f1e1"><div style="position:relative;width:210mm;height:84mm;overflow:hidden">'+hills(n)+(f'<img src="file://{W}img/gen/m_{mot}.png" style="position:absolute;right:18mm;top:10mm;height:56mm;width:auto">' if n!=40 else '')+'</div></body></html>',1260,504,False))
json.dump(items,open(W+'raster_items.json','w'))
