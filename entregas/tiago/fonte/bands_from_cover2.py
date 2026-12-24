from PIL import Image, ImageDraw, ImageEnhance
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
c=Image.open(W+'img/cover_flat.png').convert('RGB')
presets=[(90,1580,1100),(330,1600,1000),(200,1660,1050),(430,1580,900),(120,1700,1000),(300,1640,960),(60,1620,1160),(380,1700,920)]
def band(n):
    x0,y0,w=presets[n%len(presets)]; h=int(w*84/210)
    y0=min(y0,2130-h); x0=min(x0,1330-w)
    im=c.crop((x0,y0,x0+w,y0+h)).resize((1260,504),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.05)
    ImageDraw.Draw(im).rectangle((0,497,1260,504),fill=(224,178,74))
    im.save(W+f'img/gen/band_{n}.jpg',quality=92)
for n in list(range(1,32))+[40,41]: band(n)
