# Asphalt mit Flicken, Rissen und hellerem Splitt
import re,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
q=open(S+'render/tex.py').read();exec(q[:q.index("b=lerp((70,88,38)")])
rng=np.random.default_rng(11);h=fbm(90)+.6*fbm(170);a=np.array((93,92,90.))*(1+.055*fbm(4)+.05*fbm(16)+.045*rng.normal(size=(N,N)))[...,None]+light(h,3.4)[...,None]
im=Image.fromarray(np.clip(a,0,255).astype('uint8'));d=ImageDraw.Draw(im,'RGBA')
for i in range(7):
    x,y=rng.random(2)*(N-130)+10;w,b=30+rng.random()*70,24+rng.random()*50;d.rectangle([x,y,x+w,y+b],fill=(58,58,60,70),outline=(40,40,42,120))
for i in range(16):
    x,y=rng.random(2)*N;t=rng.random()*6.28
    for k in range(40):
        t+=rng.normal()*.5;u,v=x+np.cos(t)*5,y+np.sin(t)*5;d.line([x,y,u,v],fill=(44,43,42,150),width=1);x,y=u,v
save(np.asarray(im).astype(float),'weg4')
