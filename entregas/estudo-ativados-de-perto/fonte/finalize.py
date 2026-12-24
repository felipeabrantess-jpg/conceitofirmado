import subprocess,json,pypdf,pypdfium2 as pdfium
W='/tmp/claude-0/s/591295732335/scratchpad/estudo/'
subprocess.run(['python3',W+'build.py'],check=True,cwd=W)
subprocess.run(['node',W+'render.js',W+'book.html',W+'body.pdf'],check=True,cwd=W)
r=pypdf.PdfReader(W+'body.pdf');n=len(r.pages);print('pages',n)
assert n==11,n
foot=['<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:Playfair;font-style:italic;src:url(file://%sfonts/Playfair-Italic.ttf)}@font-face{font-family:Poppins;src:url(file://%sfonts/Poppins-Medium.ttf);font-weight:500}@page{size:210mm 297mm;margin:0}html,body{margin:0}.p{width:210mm;height:297mm;position:relative;page-break-after:always;overflow:hidden}.l{position:absolute;left:18mm;bottom:15.5mm;width:9mm;height:.3mm;background:#c8985c}.c{position:absolute;left:0;right:0;bottom:14.2mm;text-align:center;font-family:Poppins;font-weight:500;font-size:6.6pt;letter-spacing:.55em;color:#a9825f}.n{position:absolute;right:18mm;bottom:12mm;font-family:Playfair;font-style:italic;font-size:15pt;color:#620319}</style></head><body>'%(W,W)]
for i in range(1,n+1):
    foot.append('<div class="p"></div>' if i==1 else f'<div class="p"><div class="l"></div><div class="c">GABRIELA&nbsp;&nbsp;LOPES</div><div class="n">{i}</div></div>')
open(W+'foot.html','w').write(''.join(foot)+'</body></html>')
subprocess.run(['node',W+'render.js',W+'foot.html',W+'foot.pdf'],check=True,cwd=W)
f=pypdf.PdfReader(W+'foot.pdf');out=pypdf.PdfWriter()
for i,p in enumerate(r.pages):
    p.merge_page(f.pages[i]);out.add_page(p)
names=['Capa','Sumário','Apresentação']+[f'Módulo {k}' for k in range(1,7)]+['Minhas metas de 2027','Próximos passos']
for i,t in enumerate(names): out.add_outline_item(t,i)
out.add_metadata({'/Title':'Estudo — Encontro Ativados de Perto','/Author':'Gabriela Lopes'})
for p in out.pages: p.compress_content_streams()
out.compress_identical_objects(remove_identicals=True,remove_orphans=True)
out.write(W+'Estudo_Ativados_de_Perto.pdf')
