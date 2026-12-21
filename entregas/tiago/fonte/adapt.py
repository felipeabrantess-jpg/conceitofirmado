import subprocess, json, re, os
from PIL import Image
from pypdf import PdfReader
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
def run(*a): subprocess.run(a,check=True,cwd=W,stdout=subprocess.DEVNULL)
tight=json.load(open(W+'tight.json')) if os.path.exists(W+'tight.json') else {}
for it in range(8):
    json.dump(tight,open(W+'tight.json','w'))
    run('python3','build.py'); run('node','render.js',W+'book.html',W+'adapt.pdf')
    r=PdfReader(W+'adapt.pdf'); n=len(r.pages); res=[]
    def walk(o):
        for x in o:
            if isinstance(x,list): walk(x)
            else: res.append((x.title,r.get_destination_page_number(x)+1))
    walk(r.outline)
    keys=json.load(open(W+'keys.json')); st={k:p for k,(t,p) in zip(keys,res)}
    subprocess.run('rm -f '+W+'a-*.png',shell=True); run('pdftoppm','-r','20','-png',W+'adapt.pdf',W+'a')
    def fill(i):
        im=Image.open(W+f'a-{i:03d}.png').convert('L'); w,h=im.size; px=im.load(); last=0
        for y in range(int(h*.9)):
            if min(px[x,y] for x in range(int(w*.08),int(w*.92)))<200: last=y
        return last/h*100
    ch=0; rep=[]
    for j,k in enumerate(keys):
        if not re.fullmatch(r'd\d+',k): continue
        end=(st[keys[j+1]] if j+1<len(keys) else n+1)-1
        f=fill(end); d=k[1:]
        if f<52 and tight.get(d,0)<3: tight[d]=tight.get(d,0)+1; ch+=1
        if f<52: rep.append((d,round(f)))
    print('iter',it,'pages',n,'changed',ch,'sparse',rep,flush=True)
    if not ch: break
