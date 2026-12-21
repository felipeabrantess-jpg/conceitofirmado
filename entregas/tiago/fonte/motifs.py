import math, random
S='#b8862e'; F='#7a4a1e'; A='#4a2208'; R='#8a5a1e'; G='#e0b24a'
def svg(body,w=200,h=300): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet">{body}</svg>'
def ln(d,c=S,w=2.2,fill='none',op=1): return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
def anel():
    b=f'<ellipse cx="100" cy="190" rx="62" ry="70" fill="{G}" opacity=".18"/>'
    b+=ln('M100 120 a62 70 0 1 0 .01 0',S,5)+ln('M100 132 a50 58 0 1 0 .01 0',S,1.6)
    b+=f'<polygon points="100,52 126,80 100,108 74,80" fill="{R}" opacity=".9" stroke="{S}" stroke-width="3"/>'
    b+=ln('M100 52 L100 108 M74 80 L126 80',G,1.4)
    for i in range(8):
        a=math.radians(i*45); b+=ln(f'M{100+math.cos(a)*40:.1f} {80+math.sin(a)*40:.1f} L{100+math.cos(a)*50:.1f} {80+math.sin(a)*50:.1f}',S,1.6)
    return svg(b)
def fogo():
    b=f'<ellipse cx="100" cy="200" rx="70" ry="80" fill="{R}" opacity=".12"/>'
    p='M100 40 C128 110 168 140 160 205 C154 255 124 275 100 275 C76 275 46 255 40 205 C34 150 72 135 82 92 C92 120 108 112 112 90 C114 70 100 60 100 40Z'
    b+=f'<path d="{p}" fill="{R}" stroke="{R}" stroke-width="3" opacity=".9"/>'
    b+=f'<path d="M102 150 C120 190 140 205 138 235 C136 256 118 265 102 265 C86 265 68 256 66 235 C64 210 88 205 94 180 C98 192 106 188 106 172 C106 164 102 160 102 150Z" fill="{G}" opacity=".95"/>'
    b+='<path d="M102 205 C112 222 120 230 118 244 C116 254 108 258 102 258 C96 258 88 254 86 244 C86 232 98 230 102 205Z" fill="#fbf0d2"/>'
    return svg(b)
def lamp():
    b=f'<ellipse cx="100" cy="150" rx="86" ry="100" fill="{G}" opacity=".16"/>'
    d='M40 200 Q50 150 110 160 L150 160 Q170 160 176 148 L184 150 Q182 176 156 184 L150 184 Q150 240 100 250 Q52 244 40 200Z'
    b+=ln(d,S,3.2,fill=G)+ln('M70 190 Q100 205 130 190',S,1.6)
    b+=f'<path d="M106 150 C112 128 122 120 120 98 C132 112 142 134 134 152Z" fill="{R}" opacity=".95"/><path d="M110 150 C113 138 120 132 120 120 C128 130 130 142 126 150Z" fill="#fbf0d2"/>'
    for i in range(7):
        a=math.radians(-100+i*14); b+=ln(f'M{120+math.cos(a)*34:.1f} {112+math.sin(a)*34:.1f} L{120+math.cos(a)*52:.1f} {112+math.sin(a)*52:.1f}',S,1.8)
    return svg(b)
def flor():
    b=ln('M100 290 C96 230 104 180 100 120',F,4)+ln('M100 230 C70 220 56 196 60 170 C86 176 100 200 100 230Z',F,2.2,fill=F,op=.8)+ln('M100 200 C132 192 146 170 142 146 C116 152 102 174 100 200Z',F,2.2,fill=F,op=.8)
    for i in range(8): b+=f'<ellipse cx="100" cy="82" rx="15" ry="38" transform="rotate({i*45} 100 120)" fill="{G}" opacity=".6" stroke="{S}" stroke-width="1.6"/>'
    return svg(b+f'<circle cx="100" cy="120" r="14" fill="{R}" stroke="{S}" stroke-width="2.4"/>')
def coroa():
    b=''
    for side in (-1,1):
        for i in range(9):
            t=i/8; x=100+side*(10+52*math.sin(t*math.pi*.9)); y=250-t*170
            b+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="20" transform="rotate({side*(-35+t*70):.0f} {x:.1f} {y:.1f})" fill="{F}" opacity="{.55+.3*t:.2f}" stroke="{S}" stroke-width="1.4"/>'
    b+=ln('M100 258 Q60 238 52 160 M100 258 Q140 238 148 160',S,2.4)
    return svg(b+f'<circle cx="100" cy="64" r="12" fill="{R}" stroke="{S}" stroke-width="3"/>')
def broto():
    b=ln('M100 280 C100 230 98 190 100 150',F,5)+ln('M100 190 C60 190 34 160 38 120 C78 118 102 150 100 190Z',F,2.4,fill=F,op=.8)+ln('M100 160 C142 160 168 128 162 88 C122 88 100 120 100 160Z',F,2.4,fill=F,op=.9)+ln('M40 285 Q100 268 160 285',S,2.4)
    return svg(b+f'<circle cx="100" cy="148" r="8" fill="{G}"/>')
def estrela():
    pts=[]
    for i in range(16):
        a=math.radians(i*22.5-90); r=100 if i%4==0 else (62 if i%2==0 else 28); pts.append(f'{100+math.cos(a)*r:.1f},{150+math.sin(a)*r:.1f}')
    return svg(f'<circle cx="100" cy="150" r="96" fill="{G}" opacity=".14"/><polygon points="{" ".join(pts)}" fill="{G}" stroke="{S}" stroke-width="3" stroke-linejoin="round" opacity=".95"/><circle cx="100" cy="150" r="9" fill="#fbf0d2" stroke="{S}" stroke-width="2"/>')
def espelho():
    b=f'<ellipse cx="100" cy="115" rx="74" ry="84" fill="{G}" opacity=".22"/>'+ln('M100 32 a56 70 0 1 0 .01 0',S,5,fill='#f7efd9')+ln('M100 44 a44 58 0 1 0 .01 0',S,1.6)+ln('M60 90 Q80 60 108 58','#fff',3,op=.9)+ln('M96 186 L96 262',S,7)+ln('M80 262 Q96 280 112 262Z',S,3,fill=S)
    return svg(b)
def balanca():
    b=ln('M100 40 L100 250 M60 258 L140 258 M40 90 L160 90',S,4)+f'<circle cx="100" cy="40" r="8" fill="{R}" stroke="{S}" stroke-width="2.4"/>'
    for x in (40,160): b+=ln(f'M{x} 90 L{x-26} 170 M{x} 90 L{x+26} 170',S,1.6)+ln(f'M{x-34} 170 Q{x} 206 {x+34} 170Z',S,2.6,fill=G,op=.8)
    return svg(b)
def pao():
    d='M30 190 C20 130 70 100 100 100 C130 100 180 130 170 190 C168 220 140 232 100 232 C60 232 32 220 30 190Z'
    b=f'<ellipse cx="100" cy="170" rx="92" ry="70" fill="{G}" opacity=".18"/>'+ln(d,S,3.4,fill='#d9a95a')
    for x in (70,100,130): b+=ln(f'M{x-8} 124 Q{x} 140 {x+8} 160',S,2.4)
    return svg(b)
def livro():
    b=f'<ellipse cx="100" cy="160" rx="96" ry="76" fill="{G}" opacity=".18"/>'+ln('M100 90 C74 70 40 70 18 82 L18 228 C42 216 74 216 100 236 Z',S,3.2,fill='#f4e7c8')+ln('M100 90 C126 70 160 70 182 82 L182 228 C158 216 126 216 100 236 Z',S,3.2,fill='#efdfb8')+ln('M100 90 L100 236',S,3)
    for y in (108,128,148,168): b+=ln(f'M34 {y} Q62 {y-8} 88 {y+6} M112 {y+6} Q138 {y-8} 166 {y}',S,1.3,op=.7)
    return svg(b+f'<path d="M92 236 L92 272 L100 262 L108 272 L108 236Z" fill="{R}"/>')
def leme():
    b=f'<circle cx="100" cy="150" r="96" fill="{G}" opacity=".14"/><circle cx="100" cy="150" r="52" fill="none" stroke="{S}" stroke-width="5"/><circle cx="100" cy="150" r="14" fill="{R}" stroke="{S}" stroke-width="3"/>'
    for i in range(8):
        a=math.radians(i*45); x2,y2=100+math.cos(a)*90,150+math.sin(a)*90
        b+=ln(f'M{100+math.cos(a)*14:.1f} {150+math.sin(a)*14:.1f} L{x2:.1f} {y2:.1f}',S,4.2)+f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="8" fill="{G}" stroke="{S}" stroke-width="2.4"/>'
    return svg(b)
def oliveira():
    r=random.Random(3); b=ln('M100 290 C110 220 92 160 104 40','#6a4a22',4.5)
    for i in range(3,19):
        t=i/19; y=270-t*236; x=100+(4 if i%2 else -4)
        for s in (-1,1):
            a=math.radians(-90+s*(48+r.uniform(-6,6))); L=50*(1-t*.4); ex,ey=x+math.cos(a)*L,y+math.sin(a)*L; mx,my=(x+ex)/2,(y+ey)/2; nx,ny=-math.sin(a),math.cos(a)
            b+=f'<path d="M{x:.1f},{y:.1f} Q{mx+nx*11:.1f},{my+ny*11:.1f} {ex:.1f},{ey:.1f} Q{mx-nx*11:.1f},{my-ny*11:.1f} {x:.1f},{y:.1f}" fill="{r.choice([F,"#9a6a2e",S])}" opacity="{.6+.3*r.random():.2f}"/>'
            if r.random()<.14: b+=f'<ellipse cx="{x+math.cos(a)*22:.1f}" cy="{y+math.sin(a)*22+8:.1f}" rx="6" ry="9" fill="{A}" opacity=".85"/>'
    return svg(b)
def nuvem():
    b=f'<circle cx="100" cy="100" r="80" fill="{G}" opacity=".12"/>'+ln('M52 150 C20 150 20 100 56 100 C58 66 104 56 122 88 C156 76 178 108 156 130 C176 142 164 164 140 160 L60 160Z',S,3.4,fill='#efe6cf')
    r=random.Random(5)
    for i in range(14):
        x=48+i*8.5; y=176+r.uniform(0,40); b+=ln(f'M{x:.1f} {y:.1f} l-5 24',S,2.4,op=.8)
    return svg(b)
def frasco():
    d='M82 60 L118 60 L116 100 C150 120 164 160 150 220 C146 246 124 262 100 262 C76 262 54 246 50 220 C36 160 50 120 84 100Z'
    b=f'<ellipse cx="100" cy="190" rx="70" ry="84" fill="{G}" opacity=".16"/>'+ln(d,S,3.4,fill='#e3b45a')+ln('M72 52 L128 52',S,5)+ln('M60 170 Q100 150 140 170','#fff',2.4,op=.7)+f'<path d="M100 20 C110 32 114 40 100 48 C86 40 90 32 100 20Z" fill="{R}"/>'
    return svg(b)
def caminho():
    b=f'<ellipse cx="100" cy="170" rx="80" ry="110" fill="{G}" opacity=".15"/>'+ln('M70 290 C70 230 150 220 140 170 C132 126 66 130 80 84 C88 56 112 48 120 30',S,3.4)+ln('M120 290 C120 236 186 224 176 176 C168 134 104 138 116 92 C122 66 140 56 146 38',S,3.4)
    b+=f'<path d="M70 290 C70 230 150 220 140 170 C132 126 66 130 80 84 C88 56 112 48 120 30 L146 38 C140 56 122 66 116 92 C104 138 168 134 176 176 C186 224 120 236 120 290Z" fill="{G}" opacity=".3"/><circle cx="134" cy="26" r="9" fill="{R}" stroke="{S}" stroke-width="2.4"/>'
    return svg(b)
MOTIFS={k:v for k,v in dict(anel=anel,fogo=fogo,lamp=lamp,flor=flor,coroa=coroa,broto=broto,estrela=estrela,espelho=espelho,balanca=balanca,pao=pao,livro=livro,leme=leme,oliveira=oliveira,nuvem=nuvem,frasco=frasco,caminho=caminho).items()}
DAYMAP={1:'anel',2:'fogo',3:'lamp',4:'flor',5:'coroa',6:'broto',7:'estrela',8:'livro',9:'espelho',10:'balanca',11:'oliveira',12:'pao',13:'caminho',14:'nuvem',15:'estrela',16:'livro',17:'leme',18:'fogo',19:'oliveira',20:'lamp',21:'broto',22:'coroa',23:'caminho',24:'balanca',25:'nuvem',26:'pao',27:'flor',28:'oliveira',29:'frasco',30:'fogo',31:'anel',40:'caminho',41:'estrela'}
