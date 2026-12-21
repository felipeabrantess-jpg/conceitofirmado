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
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none"><defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecd9a2"/><stop offset=".75" stop-color="#f3e8c8"/><stop offset="1" stop-color="#f7f1e1"/></linearGradient><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f1e1" stop-opacity="0"/><stop offset="1" stop-color="#f7f1e1"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#bg)"/>{out}<rect y="{h*.62:.0f}" width="{w}" height="{h*.38:.0f}" fill="url(#fd)"/></svg>'
items=[]
for name,fn in motifs.MOTIFS.items(): items.append(('m_'+name,'<html><body style="margin:0;background:transparent"><div style="width:400px;height:600px">'+fn()+'</div></body></html>',400,600,True))
for n in list(range(1,32))+[40,41]:
    mot=motifs.DAYMAP[n]
    items.append(('band_%d'%n,'<html><body style="margin:0;background:#f7f1e1"><div style="position:relative;width:210mm;height:84mm;overflow:hidden">'+hills(n)+(f'<img src="file://{W}img/gen/m_{mot}.png" style="position:absolute;right:18mm;top:10mm;height:56mm;width:auto">' if n!=40 else '')+'</div></body></html>',1260,504,False))
json.dump(items,open(W+'raster_items.json','w'))
