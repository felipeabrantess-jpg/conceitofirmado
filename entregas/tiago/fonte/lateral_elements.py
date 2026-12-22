from PIL import Image
W='/tmp/claude-0/s/591295732335/scratchpad/tiago3/'
g=Image.open(W+'img/gold_layer.png')
crops={'ramo':(830,140,1330,690),'raizes':(780,1570,1330,2040),'vinha':(75,1650,250,2130),'galho':(130,1520,760,1990),'vinha2':(70,175,255,600)}
for k,b in crops.items():
    im=g.crop(b); bb=im.split()[3].point(lambda v:255 if v>20 else 0).getbbox(); im=im.crop(bb)
    im.save(W+f'img/gen/g_{k}.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(W+f'img/gen/g_{k}_f.png'); print(k,im.size)
