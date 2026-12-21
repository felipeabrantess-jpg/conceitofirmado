import json, re, html, sys, os
from bs4 import BeautifulSoup, NavigableString, Tag
import pyphen
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
pages=json.load(open(W+'toc_pages.json')) if len(sys.argv)>1 and sys.argv[1]=='final' else None
TIGHT=json.load(open(W+'tight.json')) if os.path.exists(W+'tight.json') else {}
dic=pyphen.Pyphen(lang='pt_BR'); SHY='\u00ad'
soup=BeautifulSoup(open(W+'t.html',encoding='utf8').read(),'html.parser')
els=[e for e in soup.children if getattr(e,'name',None)]
cut=[i for i,e in enumerate(els) if e.name=='h1' and e.get_text(strip=True).startswith('Correções')][0]
els=els[:cut]
toc_refs={}
for e in els:
    if e.name=='h1': break
    if e.name=='p':
        m=re.match(r'Dia (\d+) · (.*?) \| (.*)',e.get_text(' ',strip=True))
        if m: toc_refs[int(m.group(1))]=m.group(3)
h1s=[i for i,e in enumerate(els) if e.name=='h1']
secs=[(els[a].get_text(' ',strip=True),els[a+1:b]) for a,b in zip(h1s,h1s[1:]+[len(els)])]
def hy(t): return re.sub(r"[A-Za-zÀ-ÿ]+",lambda m: dic.inserted(m.group(0),hyphen=SHY) if len(m.group(0))>6 else m.group(0),t)
def inner(el):
    out=[]
    for c in el.contents:
        if isinstance(c,NavigableString):
            for p in re.split(r'(_{3,})',str(c).replace('\xa0',' ')):
                if re.fullmatch(r'_{3,}',p): out.append(f'<span class="bl" style="width:{max(10,min(len(p),48))*1.25:.0f}mm"></span>')
                else: out.append(html.escape(hy(p),quote=False))
        elif c.name in ('em','strong','i','b'): out.append(f'<{c.name}>{inner(c)}</{c.name}>')
        elif c.name=='br': out.append('<br>')
        else: out.append(inner(c))
    return ''.join(out)
def plain(el): return el.get_text('').replace('\xa0',' ').strip()
def only_strong(p):
    tags=[c for c in p.contents if not (isinstance(c,NavigableString) and not str(c).strip())]
    return len(tags)==1 and isinstance(tags[0],Tag) and tags[0].name=='strong'
css=open(W+'style.css',encoding='utf8').read().replace('__W__',W)
out=[]; A=out.append; keys=[]
A(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Enraizados — Epístola de Tiago</title><style>{css}</style></head><body>')
A(f'<section class="fullpage"><img class="bgimg" src="file://{W}img/capa.jpg"></section>')
def pg(k): return pages.get(k,'00') if pages else '00'
days=[(t,b) for t,b in secs if t.startswith('Dia ')]
A('<section class="toc"><div class="eyebrow">ENRAIZADOS · EPÍSTOLA DE TIAGO</div><div class="th">Sumário</div><div class="rule"></div>')
A(f'<a class="tr big" href="#intro"><span class="tt">Introdução</span><span class="td"></span><span class="tp">{pg("intro")}</span></a>')
for t,b in days:
    m=re.match(r'Dia (\d+) · (.*)',t); n=int(m.group(1))
    A(f'<a class="tr" href="#d{n}"><span class="tn">{n:02d}</span><span class="tt">{html.escape(m.group(2))}</span><span class="tref">{html.escape(toc_refs.get(n,""))}</span><span class="td"></span><span class="tp">{pg("d"+str(n))}</span></a>')
A(f'<a class="tr big" href="#concl"><span class="tt">Conclusão</span><span class="td"></span><span class="tp">{pg("concl")}</span></a></section>')
def opener(num_html,title,band,extra=''):
    return f'<div class="opener"><div class="band"><img class="bandimg" src="file://{W}img/gen/band_{band}.jpg"><div class="band-top">ENRAIZADOS · EPÍSTOLA DE TIAGO</div>{num_html}</div><div class="otitle"><h1>{html.escape(title)}</h1><div class="rule"></div>{extra}</div></div>'
def paras(elist,callout=False):
    seen=False
    for e in elist:
        if e.name=='p':
            if only_strong(e): A(f'<p class="{"callout" if callout else "sub"}">{inner(e)}</p>')
            else: A(f'<p class="{"" if seen else "first"}">{inner(e)}</p>'); seen=True
        elif e.name=='ul': A('<ul>'+''.join(f'<li>{inner(li.find("p") or li)}</li>' for li in e.find_all('li',recursive=False))+'</ul>')
        elif e.name=='blockquote': A(f'<p class="callout">{inner(e.find("p") or e)}</p>')
        elif e.name in ('h2','h3'): A(f'<p class="sub">{inner(e)}</p>')
t,b=secs[0]
A('<section class="chap" id="intro">'+opener('<div class="band-label">UM CONVITE PARA JANEIRO</div>','Introdução',40)+'<div class="cols">'); paras(b,True); A('</div></section>'); keys.append('intro')
for t,b in days:
    m=re.match(r'Dia (\d+) · (.*)',t); n=int(m.group(1)); title=m.group(2)
    bq=[e for e in b if e.name=='blockquote'][0]; pp=bq.find('p'); ems=pp.find_all('em',recursive=False)
    vtxt=re.sub(r'^“|”$','',inner(ems[0]).strip()); vref=plain(ems[-1]) if len(ems)>1 else ''
    leit=[e for e in b if e.name=='p' and plain(e).startswith('Leitura bíblica')]
    leit_txt=plain(leit[0]).split('·',1)[1].strip() if leit else toc_refs.get(n,'')
    i_fr=[i for i,e in enumerate(b) if e.name=='h2' and plain(e).startswith('Frase de destaque')][0]
    i_at=[i for i,e in enumerate(b) if e.name=='h2' and plain(e).startswith('Atividade')][0]
    i_or=[i for i,e in enumerate(b) if e.name=='h2' and plain(e)=='Oração'][0]
    start=[i for i,e in enumerate(b) if e is bq][0]+1
    body=[e for e in b[start:i_fr] if e not in leit]
    frase=b[i_fr+1]; at_title=plain(b[i_at]).split('·',1)[1].strip(); at_els=b[i_at+1:i_or]; orac=b[i_or+1:]
    A(f'<section class="chap day t{TIGHT.get(str(n),0)}" id="d{n}">')
    A(opener(f'<div class="band-num"><span class="dl">DIA</span><span class="dn">{n:02d}</span></div>',title,n,f'<div class="leitura"><span>LEITURA BÍBLICA</span> {html.escape(leit_txt)}</div>'))
    A(f'<div class="verse"><div class="vq">“</div><div class="vt">{vtxt}</div><div class="vr">{html.escape(vref.upper())}</div></div><div class="cols">')
    N=len(body); pos=max(2,round(N*0.55)); cnt=0
    for i,e in enumerate(body):
        if e.name=='p':
            if only_strong(e): A(f'<p class="sub">{inner(e)}</p>')
            else: cnt+=1; A(f'<p class="{"first" if cnt==1 else ""}">{inner(e)}</p>')
        elif e.name=='ul': A('<ul>'+''.join(f'<li>{inner(li.find("p") or li)}</li>' for li in e.find_all('li',recursive=False))+'</ul>')
        elif e.name in ('h2','h3'): A(f'<p class="sub">{inner(e)}</p>')
        if i+1==pos: A(f'<div class="destaque"><span class="dk">◆</span><blockquote>{inner(frase)}</blockquote></div>')
    A('</div><div class="blocks"><div class="ativ"><div class="ahead"><div class="lab">ATIVIDADE PRÁTICA</div><div class="at">'+html.escape(at_title)+'</div>')
    head_open=True; card=False; gabs=[]
    for e in at_els:
        tx=plain(e)
        if e.name=='h3':
            if head_open: A('</div>'); head_open=False
            if card: A('</div>')
            card=True; mm=re.match(r'(\d+)\.\s*(.*)',tx)
            A('<div class="stp"><div class="st"><b>'+(mm.group(1) if mm else '')+'</b><span>'+html.escape(mm.group(2) if mm else tx)+'</span></div>')
        elif e.name=='p':
            if re.match(r'^(Gabarito|Conferência)',tx):
                if card: A('</div>'); card=False
                gabs.append(f'<div class="gab">{inner(e)}</div>'); continue
            if re.fullmatch(r'_{3,}',tx): A('<div class="wl"></div>')
            elif re.match(r'^\(\s*\)',tx): A('<p class="tf"><span class="cb"></span><span>'+re.sub(r'^\(\s*\)\s*','',inner(e))+'</span></p>')
            else: A(f'<p>{inner(e)}</p>')
        elif e.name=='ul':
            for li in e.find_all('li',recursive=False):
                p=li.find('p') or li; mm=re.match(r'([A-Z])\.\s*(.*)',plain(p))
                if mm: A(f'<div class="opt"><b>{mm.group(1)}</b><span>{html.escape(hy(mm.group(2)),quote=False)}</span></div>')
                else: A(f'<div class="opt"><b>•</b><span>{inner(p)}</span></div>')
    if head_open: A('</div>')
    if card: A('</div>')
    A(''.join(gabs)+'</div><div class="oracao"><div class="script">Oração</div><div class="obox">')
    for e in orac:
        if e.name=='p': A(f'<p>{inner(e)}</p>')
    A('</div></div></div></section>'); keys.append(f'd{n}')
t,b=[x for x in secs if x[0]=='Conclusão'][0]
A('<section class="chap" id="concl">'+opener('<div class="band-label">PERTENCEMOS A JESUS</div>','Conclusão',41)+'<div class="cols">'); paras(b,True)
A(f'</div><img class="medal" src="file://{W}img/gen/m_anel.png"></section></body></html>'); keys.append('concl')
open(W+'book.html','w',encoding='utf8').write('\n'.join(out)); json.dump(keys,open(W+'keys.json','w')); print('ok',len(keys))
