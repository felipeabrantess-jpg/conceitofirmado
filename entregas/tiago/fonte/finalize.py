import subprocess, json, re, sys
sys.path.insert(0,'.')
import motifs
from pypdf import PdfReader, PdfWriter
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
def run(*a): subprocess.run(a,check=True,cwd=W,stdout=subprocess.DEVNULL)
def outline(pdf):
    r=PdfReader(pdf); res=[]
    def walk(o):
        for it in o:
            if isinstance(it,list): walk(it)
            else: res.append((it.title,r.get_destination_page_number(it)+1))
    walk(r.outline); return res,len(r.pages)
run('python3','build.py'); run('node','render.js',W+'book.html',W+'pass1.pdf')
keys=json.load(open(W+'keys.json')); ol,n=outline(W+'pass1.pdf'); assert len(ol)==len(keys),(len(ol),len(keys))
pages={k:p for k,(t,p) in zip(keys,ol)}; json.dump(pages,open(W+'toc_pages.json','w'))
run('python3','build.py','final'); run('node','render.js',W+'book.html',W+'pass2.pdf')
ol2,n2=outline(W+'pass2.pdf'); assert {k:p for k,(t,p) in zip(keys,ol2)}==pages,'unstable'
order=list(pages.items()); sel={}
ELEM=[('ramo',40,17),('vinha',15,15),('raizes',40,17),('vinha2',15,15),('galho',44,17)]
for idx,(k,sp) in enumerate(order):
    ep=(order[idx+1][1] if idx+1<len(order) else n2+1)-1
    nn=int(k[1:]) if re.fullmatch(r'd\d+',k) else 0
    side='right' if (nn%2==1 or nn==0) else 'left'
    for j,pp in enumerate([sp+1,sp+3]):
        if pp<=ep and k!='intro': sel[pp]=(ELEM[(nn+j*2)%len(ELEM)],side,[62,150][j])
foot=['<!doctype html><html><head><meta charset=utf-8><style>@font-face{font-family:Playfair;src:url(file://%sfonts/Playfair-Italic.ttf);font-style:italic}@font-face{font-family:Poppins;src:url(file://%sfonts/Poppins-Medium.ttf)}@page{size:210mm 297mm;margin:0}html,body{margin:0}.a{position:absolute}.p{width:210mm;height:297mm;position:relative;break-after:page;overflow:hidden}.n{position:absolute;bottom:11mm;right:18mm;font-family:Playfair;font-style:italic;font-size:15pt;color:#5a2a0e}.g{position:absolute;bottom:12.5mm;left:0;right:0;text-align:center;font-family:Poppins;font-size:6.6pt;letter-spacing:.55em;color:#a8742a}.l{position:absolute;bottom:14mm;left:18mm;width:8mm;height:.5mm;background:#c9953a}</style></head><body>'%(W,W)]
for i in range(1,n2+1):
    art=''
    if i in sel:
        (name,wd,vis),side,y=sel[i]
        from PIL import Image as _I
        iw,ih=_I.open(W+f'img/gen/g_{name}.png').size; hh=wd*ih/iw
        if vis>=wd: x=(210-wd-1.5) if side=='right' else 1.5
        else: x=(210-vis) if side=='right' else (vis-wd)
        fn=f'g_{name}.png' if side=='right' else f'g_{name}_f.png'
        art=f'<div class="a" style="left:{x}mm;top:{y}mm;width:{wd}mm;height:{hh:.1f}mm"><img src="file://{W}img/gen/{fn}" style="width:100%;height:100%"></div>'
    foot.append('<div class="p"></div>' if i==1 else f'<div class="p">{art}<div class="l"></div><div class="g">GABRIELA &nbsp;LOPES</div><div class="n">{i}</div></div>')
foot.append('</body></html>'); open(W+'foot.html','w').write(''.join(foot)); run('node','render.js',W+'foot.html',W+'foot.pdf')
base=PdfReader(W+'pass2.pdf'); ft=PdfReader(W+'foot.pdf'); w=PdfWriter()
for i,pg in enumerate(base.pages): pg.merge_page(ft.pages[i]); w.add_page(pg)
w.add_metadata({'/Title':'Enraizados — Epístola de Tiago','/Author':'Gabriela Lopes'})
w.add_outline_item('Capa',0); w.add_outline_item('Sumário',1)
for k,(t,p) in zip(keys,ol2): w.add_outline_item(t,p-1)
for pg in w.pages: pg.compress_content_streams()
w.compress_identical_objects(remove_identicals=True,remove_unreferenced=True)
w.write(W+'Devocional_Tiago.pdf'); print('pages',n2)
