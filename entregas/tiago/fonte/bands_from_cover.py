from PIL import Image, ImageDraw, ImageEnhance
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
c=Image.open(W+'img/cover_flat.png').convert('RGB')
presets=[(205,1585,1125),(260,1590,1040),(330,1600,1000),(220,1610,1080),(290,1580,1020),(200,1600,1100),(310,1595,1010),(240,1585,1060)]
def band(n):
    x0,y0,w=presets[n%len(presets)]; h=int(w*84/210)
    im=c.crop((x0,y0,x0+w,y0+h))
    if n%2==0: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((1260,504),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.06)
    d=ImageDraw.Draw(im); d.rectangle((0,497,1260,504),fill=(224,178,74))
    im.save(W+f'img/gen/band_{n}.jpg',quality=92)
for n in list(range(1,32))+[40,41]: band(n)
