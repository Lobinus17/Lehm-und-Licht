import sys,glob,os
from PIL import Image
N=sys.argv[2:];im=[]
for n in N:
    i=Image.open(f'out/{n}.png');i=i.crop(i.getbbox());im.append(i)
W=1800;x=y=m=0;o=Image.new('RGBA',(W,1500),(112,140,70,255))
for i in im:
    if x+i.width>W:x=0;y+=m+8;m=0
    o.alpha_composite(i,(x,y)) if y+i.height<1500 else None;x+=i.width+8;m=max(m,i.height)
o.crop((0,0,W,min(1500,y+m))).convert('RGB').save(sys.argv[1])
