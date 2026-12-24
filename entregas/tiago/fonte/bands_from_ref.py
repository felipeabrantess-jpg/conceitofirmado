from PIL import Image, ImageDraw, ImageEnhance
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
c=Image.open(W+'img/ref_site.png').convert('RGB')
# recortes da parte de galhos (sem rosto), proporcao 2.5:1
presets=[(0,443,800),(40,425,820),(80,410,800),(20,430,780),(60,440,800),(0,400,810),(100,420,780),(30,415,830)]
def band(n):
    x0,y0,w=presets[n%len(presets)]; h=int(w*84/210)
    y0=min(y0,763-h)
    im=c.crop((x0,y0,x0+w,y0+h)).resize((1260,504),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.04)
    import numpy as np
    a=np.array(im).astype(float); W_=a.shape[1]
    t=np.clip(1-(np.arange(W_)/(W_*0.5)),0,1)**1.4*0.93
    cream=np.array([247,241,225],float)
    a=a*(1-t[None,:,None])+cream[None,None,:]*t[None,:,None]
    im=Image.fromarray(a.astype('uint8'))
    ImageDraw.Draw(im).rectangle((0,497,1260,504),fill=(201,149,58))
    im.save(W+f'img/gen/band_{n}.jpg',quality=92)
for n in list(range(1,32))+[40,41]: band(n)
