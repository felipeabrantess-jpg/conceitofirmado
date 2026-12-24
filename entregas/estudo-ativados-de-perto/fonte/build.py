import json,html,re,pyphen
D=pyphen.Pyphen(lang='pt_BR')
def hy(t):
    return re.sub(r'[A-Za-zÀ-ÿ]{7,}',lambda m:D.inserted(m.group(0),hyphen='\u00ad'),t)
M=json.load(open('mod.json'))
W='/tmp/claude-0/s/591295732335/scratchpad/estudo/'
css='''
@font-face{font-family:Playfair;src:url(file://%(W)sfonts/Playfair.ttf);font-weight:400 900}
@font-face{font-family:Playfair;font-style:italic;src:url(file://%(W)sfonts/Playfair-Italic.ttf);font-weight:400 900}
@font-face{font-family:Lora;src:url(file://%(W)sfonts/Lora.ttf);font-weight:400 700}
@font-face{font-family:Lora;font-style:italic;src:url(file://%(W)sfonts/Lora-Italic.ttf);font-weight:400 700}
@font-face{font-family:Poppins;src:url(file://%(W)sfonts/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:Poppins;src:url(file://%(W)sfonts/Poppins-SemiBold.ttf);font-weight:600}
@font-face{font-family:GV;src:url(file://%(W)sfonts/GreatVibes.ttf)}
@page{size:210mm 297mm;margin:0}
:root{--b:#620319;--iv:#fcf6ee;--pe:#f5dec9;--tan:#a9825f;--go:#c8985c;--ink:#33221f;--c1:#f8ebdf;--c2:#fffaf4}
*{box-sizing:border-box}html,body{margin:0;background:var(--iv);-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Lora,serif;color:var(--ink);font-size:10.6pt;line-height:16.6pt;hyphens:manual}
.pg{width:210mm;height:297mm;overflow:hidden;position:relative;page-break-after:always;break-after:page}
.sec{width:210mm;height:297mm;display:flex;flex-direction:column;break-before:page;padding:0 18mm 29mm;overflow:hidden;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sec.first{break-before:auto}
.lab{font-family:Poppins;font-weight:500;font-size:6.8pt;letter-spacing:.3em;color:var(--tan);text-transform:uppercase}
.band{flex:none;margin:0 -18mm;height:56mm;position:relative;background-size:cover;background-position:center}
.band::after{content:'';position:absolute;left:0;right:0;bottom:0;height:12mm;background:linear-gradient(rgba(252,246,238,0),#fcf6ee)}
.band .top{position:absolute;top:13mm;left:18mm;color:var(--b)}
.band .num{position:absolute;left:18mm;bottom:8mm;z-index:2;display:flex;align-items:flex-end;gap:3mm}
.band .dl{font-family:Poppins;font-weight:500;font-size:8pt;letter-spacing:.4em;color:var(--b);writing-mode:vertical-rl;transform:rotate(180deg);margin-bottom:5mm}
.band .dn{font-family:Playfair;font-size:70pt;line-height:.9;color:var(--b);letter-spacing:-.02em}
h1{font-family:Playfair;font-weight:400;font-size:26pt;line-height:1.1;color:var(--b);margin:7mm 0 3mm;max-width:150mm}
.rule{width:22mm;height:1.2mm;background:var(--b);margin-bottom:4mm}
.ideia{margin:5mm 0 5mm;border-left:1.2mm solid var(--b);background:var(--c1);padding:5mm 6mm;border-radius:0 3mm 3mm 0;break-inside:avoid}
.ideia .lab{display:block;margin-bottom:2mm}
.ideia p{margin:0;font-family:Playfair;font-style:italic;font-size:13.4pt;line-height:19pt;color:var(--b)}
.cols{column-count:2;column-gap:9mm;text-align:justify;hyphens:manual}
.cols p{margin:0 0 3.1mm;orphans:3;widows:3}
.cols p b{font-weight:600;color:var(--b)}
.cols p.first::first-letter{font-family:Playfair;font-size:36pt;line-height:.82;float:left;color:var(--b);padding:1.6mm 1.6mm 0 0}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:auto;padding-top:6mm;break-inside:avoid}
.cols{flex:none}.sec h1,.sec .rule,.sec .ideia{flex:none}
.three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:5mm;margin-top:auto}
.three div{border:.3mm solid var(--go);background:var(--c2);border-radius:2mm;padding:5mm}
.three h3{font-family:Playfair;font-weight:400;font-size:15pt;color:var(--b);margin:1mm 0 2mm}
.three p{margin:0;font-size:9.2pt;line-height:13.4pt}
.ws .band{height:46mm}.ws h1{margin-top:5mm}
.refl{background:var(--c1);border-left:1.2mm solid var(--b);padding:5mm 5mm 4mm;border-radius:0 2mm 2mm 0}
.refl .q{font-weight:500;font-size:9.4pt;line-height:13.6pt;margin:2.5mm 0 0}
.refl .ln{border-bottom:.25mm solid #d9c3ac;height:6.4mm}
.refl .ln:last-child{margin-bottom:1mm}
.ativ{border:.3mm solid var(--go);background:var(--c2);padding:5mm;border-radius:2mm}
.ativ p{margin:2.5mm 0 0;font-size:9.4pt;line-height:14pt}
h2{font-family:Playfair;font-weight:400;font-size:26pt;color:var(--b);margin:20mm 0 3mm}
/* capa */
.capa{background:var(--pe);text-align:center}
.capa .img{position:absolute;left:0;right:0;bottom:0;height:150mm;background-size:cover;background-position:center bottom}
.capa .img::before{content:'';position:absolute;left:0;right:0;top:0;height:40mm;background:linear-gradient(#f5dec9,rgba(245,222,201,0))}
.capa .t{position:absolute;top:52mm;left:0;right:0}
.capa .l1{font-family:Poppins;font-weight:500;font-size:9pt;letter-spacing:.42em;color:var(--b)}
.capa .l2{font-family:Playfair;font-size:50pt;line-height:1;color:var(--b);margin:9mm 0 3mm}
.capa .tag{display:inline-block;background:var(--b);color:#fcf6ee;font-family:Poppins;font-weight:500;font-size:9pt;letter-spacing:.3em;padding:2.4mm 6mm;margin-top:4mm}
.capa .l4{font-family:Poppins;font-weight:500;font-size:9pt;letter-spacing:.4em;color:var(--tan);margin-top:10mm}
/* sumario */
.toc h2{margin-top:22mm}
.toc .row{display:flex;align-items:baseline;gap:3mm;margin:0 0 5.2mm;color:var(--ink);text-decoration:none}
.toc .n{font-family:Playfair;font-size:15pt;color:var(--b);width:9mm}
.toc .tt{font-size:10pt}
.toc .dots{flex:1;border-bottom:.5mm dotted var(--tan);transform:translateY(-1mm)}
.toc .pn{font-family:Poppins;font-weight:500;font-size:8pt;color:var(--tan)}
/* worksheet */
.ws .blk{margin:0 0 4mm;border:.3mm solid var(--go);background:var(--c2);border-radius:2mm;padding:5mm 6mm;break-inside:avoid}
.ws .blk h3{font-family:Playfair;font-weight:400;font-size:15pt;color:var(--b);margin:1mm 0 2mm}
.ws .row2{display:grid;grid-template-columns:8mm 1fr 8mm 1fr;gap:3mm;align-items:end;margin-top:3mm}
.ws .m{font-family:Poppins;font-weight:500;font-size:6.6pt;letter-spacing:.2em;color:var(--tan)}
.ws .ln{border-bottom:.25mm solid #d9c3ac;height:5.4mm}
.dest{margin:5mm 12mm;text-align:center;position:relative;border-top:.25mm solid var(--go);border-bottom:.25mm solid var(--go);padding:5mm 0;break-inside:avoid}
.close .ck{margin:0 0 3.4mm;padding-left:7mm;position:relative}
.close .ck::before{content:'';position:absolute;left:0;top:1.4mm;width:3.4mm;height:3.4mm;border:.3mm solid var(--b);border-radius:.8mm}
.fin{margin-top:auto;text-align:center;break-inside:avoid}
.fin p{font-family:Playfair;font-style:italic;font-size:14pt;line-height:21pt;color:var(--b);margin:3mm 12mm 0}
'''%{'W':W}
bands=[f"background-image:url(file://{W}img/band{i}.jpg)" for i in range(8)]
H=['<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Estudo — Encontro Ativados de Perto</title><style>',css,'</style></head><body>']
H.append(f'<div class="pg capa"><div class="img" style="background-image:url(file://{W}img/capa_baixo.jpg)"></div><div class="t"><div class="l1">— ESTUDO DO ENCONTRO —</div><div class="l2">Ativados<br>de Perto</div><div class="tag">CORAGEM PARA 2027</div><div class="l4">GABRIELA LOPES</div></div></div>')
TOC=json.load(open('toc.json')) if __import__('os').path.exists('toc.json') else {}
def pn(k): return TOC.get(k,'')
H.append('<section class="sec toc first" id="sum"><h2>Sumário</h2><div class="rule"></div>')
rows=[('ap','','Apresentação do estudo')]+[(f'm{m["n"]}',f'{m["n"]:02d}',m['t']) for m in M]+[('ws','','Minhas metas de 2027'),('fim','','Próximos passos e encerramento')]
for k,n,t in rows:
    H.append(f'<a class="row" href="#{k}"><span class="n">{n}</span><span class="tt">{t}</span><span class="dots"></span><span class="pn">{pn(k)}</span></a>')
H.append('<div style="margin-top:auto;text-align:center"><span class="lab">TEMA DO ENCONTRO</span><p style="font-family:Playfair;font-style:italic;font-size:15pt;line-height:22pt;color:var(--b);margin:3mm 14mm 0">Superar a zona de conforto e planejar o próximo ano com metas práticas.</p></div></section>')
# apresentacao
H.append(f'<section class="sec" id="ap"><div class="band" style="{bands[0]}"><div class="top lab">ESTUDO · ATIVADOS DE PERTO</div></div><h1>Apresentação do estudo</h1><div class="rule"></div><div class="cols">')
ap=["Este material organiza, em formato de estudo, os principais ensinamentos do encontro “Ativados de Perto”, conduzido por Gabriela Lopes em dezembro de 2026. O tema central foi a superação da zona de conforto e a construção de metas práticas para o ano de 2027.",
"A reunião partiu de uma constatação: a estagnação decorre da falta de coragem para enfrentar desafios. A partir dela, foram estabelecidas metas tangíveis nas dimensões do corpo, da alma e do espírito, e a responsabilidade pessoal foi destacada como fator essencial para evitar a passividade e promover mudanças.",
"Foram definidos ainda um programa de leitura anual e o incentivo a reconhecer e monetizar talentos do cotidiano. O encontro terminou com o compromisso coletivo com o sucesso dos projetos futuros.",
"<b>Como usar este estudo.</b> São seis módulos. Cada um traz o que foi abordado, uma ideia central, perguntas para reflexão com espaço para escrever e uma atividade prática. Ao final, há uma folha para registrar suas metas de 2027 e os próximos passos combinados com o grupo.",
"Para aproveitar melhor, estude um módulo por vez, responda às perguntas por escrito e comece pela atividade prática antes de avançar para o módulo seguinte."]
for i,p in enumerate(ap): H.append(f'<p class="{"first" if i==0 else ""}">{hy(p) if "<b>" not in p else p}</p>')
H.append('</div><div class="three"><div><span class="lab">dimensão 1</span><h3>Corpo</h3><p>Saúde física: alimentação, movimento, sono e exames.</p></div><div><span class="lab">dimensão 2</span><h3>Alma</h3><p>Emoções e relações: terapia, ajuda e convivência intencional.</p></div><div><span class="lab">dimensão 3</span><h3>Espírito</h3><p>Vida com Deus: primícias e disciplina espiritual.</p></div></div></section>')
for m in M:
    b=bands[m['n']%8]
    H.append(f'<section class="sec" id="m{m["n"]}"><div class="band" style="{b}"><div class="top lab">ESTUDO · ATIVADOS DE PERTO</div><div class="num"><span class="dl">MÓDULO</span><span class="dn">{m["n"]:02d}</span></div></div><h1>{m["t"]}</h1><div class="rule"></div>')
    H.append(f'<div class="ideia"><span class="lab">IDEIA CENTRAL</span><p>{hy(m["ideia"])}</p></div><div class="cols"'+(' style="font-size:9.8pt;line-height:15pt"' if m['n']==5 else '')+'>')
    for i,p in enumerate(m['corpo']):
        t=hy(p); t=re.sub(r'^(Corpo|Alma|Es\u00adpí\u00adri\u00adto)\.',lambda mm:'<b>'+mm.group(1)+'.</b>',t)
        H.append(f'<p class="{"first" if i==0 else ""}">{t}</p>')
    H.append('</div><div class="grid2"><div class="refl"><span class="lab">PARA REFLETIR</span>')
    for q in m['perg']: H.append(f'<p class="q">{q}</p><div class="ln"></div>')
    H.append(f'</div><div class="ativ"><span class="lab">ATIVIDADE PRÁTICA</span><p>{m["pratica"]}</p></div></div></section>')
# worksheet
H.append(f'<section class="sec ws" id="ws"><div class="band" style="{bands[3]}"><div class="top lab">ESTUDO · ATIVADOS DE PERTO</div></div><h1>Minhas metas de 2027</h1><div class="rule"></div><p style="margin:0 0 5mm">Defina duas metas tangíveis e possíveis para cada área. Ao lado, identifique o vilão que atrapalha aquele objetivo, para ser cobrado depois.</p>')
for t,sub in [('Corpo','saúde física'),('Alma','emoções e relações'),('Espírito','vida com Deus')]:
    H.append(f'<div class="blk"><span class="lab">{sub}</span><h3>{t}</h3>')
    for k in (1,2): H.append(f'<div class="row2"><span class="m">META {k}</span><div class="ln"></div><span class="m">VILÃO</span><div class="ln"></div></div>')
    H.append('</div>')
H.append('</section>')
# fechamento
H.append(f'<section class="sec close" id="fim"><div class="band" style="{bands[5]}"><div class="top lab">ESTUDO · ATIVADOS DE PERTO</div></div><h1>Próximos passos e encerramento</h1><div class="rule"></div><div class="cols">')
fim=["No encerramento, Gabriela reforçou o compromisso coletivo com o sucesso dos projetos e pediu que todas mantenham a coragem diante dos desafios de 2027. Foi lembrado também o evento Conexão e Cura, previsto para maio, com a participação de integrantes do grupo como empresárias.",
"Os combinados do encontro, para o grupo todo, são estes:"]
for i,p in enumerate(fim): H.append(f'<p class="{"first" if i==0 else ""}">{hy(p)}</p>')
H.append('</div><div style="margin-top:2mm">')
for c in ["Continuar a afirmação diária diante do espelho, ao acordar, durante a próxima semana, declarando palavras positivas sobre si mesma.","Definir 2 metas tangíveis por área da vida, em papel ou caderno, para corpo, alma e espírito, visando 2027, identificando ao lado os vilões que atrapalham cada objetivo.","Ler 12 livros de desenvolvimento e estudar 12 livros da Bíblia ao longo de 2027, acompanhando a meta mensal de leitura proposta para o grupo.","Receber o mapa de sonhos de 2027, que será enviado como um mural às participantes do grupo, e o caderno de metas."]:
    H.append(f'<p class="ck">{c}</p>')
H.append('</div><div class="fin"><span class="lab">PARA GUARDAR NO CORAÇÃO</span><p>Coragem não é ausência de medo, é dar o primeiro passo mesmo assim, todos os dias.</p></div></section>')
H.append('</body></html>')
open('book.html','w').write(''.join(H))
