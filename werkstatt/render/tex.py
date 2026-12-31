# Nahtlose Bodentexturen
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
rng=np.random.default_rng(4);N=512
def fbm(sc,oc=5,n=N,rough=.55,ax=1,ay=1):
    f=np.fft.fftfreq(n)*n;k=np.sqrt((f[:,None]*ay)**2+(f[None]*ax)**2);k[0,0]=1;a=1/(1+(k/sc)**2)**(1.1/ rough*.5)*(k>0);x=np.real(np.fft.ifft2(np.fft.fft2(rng.normal(size=(n,n)))*a));x-=x.mean();return x/x.std()
def lerp(a,b,t):t=np.clip(t,0,1)[...,None];return np.array(a)*(1-t)+np.array(b)*t
def light(h,s):gx=np.roll(h,-1,1)-np.roll(h,1,1);gy=np.roll(h,-1,0)-np.roll(h,1,0);return (gx*.8+gy*.6)*s
def save(a,n,q=82):Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f'/home/claude/spiel/tex/{n}.webp',quality=q,method=6)
def blades(base,cols,n,l,w=1,lean=2):
    im=Image.fromarray(np.clip(base,0,255).astype('uint8')).resize((N*2,N*2),3);d=ImageDraw.Draw(im);X=rng.random(n)*N*2;Y=np.sort(rng.random(n)*N*2);big=fbm(5)
    for x,y in zip(X,Y):
        b=big[int(y/2)%N,int(x/2)%N];c=np.array(cols[rng.integers(len(cols))])*(1+.10*b+rng.normal()*.09);L=l*(.6+.8*rng.random())*2;q=rng.normal()*lean*2;c=tuple(int(max(0,min(255,v))) for v in c)
        for ox in(-N*2,0,N*2):
            if -20<x+ox<N*2+20:
                for oy in(0,N*2):
                    if -30<y+oy-N*2*0<N*2+30:d.line([(x+ox,y+oy),(x+ox+q,y+oy-L)],fill=c,width=w)
    return np.asarray(im.resize((N,N),1)).astype(float)
b=lerp((70,88,38),(112,128,58),.5+.3*fbm(6)+.15*fbm(40))
g=blades(b,[(96,120,50),(118,142,62),(84,106,42),(138,156,78),(104,126,56)],52000,4);g*=(1+.055*fbm(3))[...,None];save(g,'gras')
w=g*np.array([1.05,1.06,.98]);w=blades(w,[(132,156,70),(150,170,86),(118,146,60)],16000,6);im=Image.fromarray(np.clip(w,0,255).astype('uint8')).resize((N*2,N*2),3);d=ImageDraw.Draw(im)
for i in range(1900):
    x,y=rng.random(2)*(N*2-12)+6;c=[(232,212,96),(240,236,224),(206,96,118),(190,150,205),(232,200,80)][rng.integers(5)];r=1.3+rng.random()*1.5;d.ellipse([x-r+1,y-r*.7+2,x+r+1,y+r*.7+2],fill=(70,90,40));d.ellipse([x-r,y-r*.7,x+r,y+r*.7],fill=c)
save(np.asarray(im.resize((N,N),1)).astype(float),'wiese')
b=lerp((52,56,28),(92,78,46),.5+.2*fbm(10)+.2*fbm(70));b=blades(b,[(70,86,36),(104,84,48),(58,72,32),(124,100,60),(84,66,38)],26000,2.5,1,3);save(b*.92,'wald')
h=fbm(14)+.35*fbm(90);save(lerp((186,160,112),(224,202,154),.5+.25*fbm(8)+.1*rng.normal(size=(N,N)))+light(h,9)[...,None],'sand')
def zellen(n,jit=1):
    p=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)+.5+(rng.random((n*n,2))-.5)*jit;p=p/n*N;y,x=np.mgrid[:N,:N];d1=np.full((N,N),1e9);d2=d1.copy();ix=np.zeros((N,N),int)
    for i,(px,py) in enumerate(p):
        dx=np.abs(x-px);dx=np.minimum(dx,N-dx);dy=np.abs(y-py);dy=np.minimum(dy,N-dy);d=np.hypot(dx,dy);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));ix=np.where(m,i,ix);d1=np.where(m,d,d1)
    return d2-d1,ix
def steine(n,c1,c2,fuge,gap=3.5,jit=.8,relief=18):
    e,i=zellen(n,jit);t=rng.random(n*n)[i];h=np.clip(e/gap,0,1.6);h=np.asarray(Image.fromarray((h*150).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))).astype(float)/150;a=lerp(c1,c2,t+.12*fbm(50));m=np.clip((e-1)/gap,0,1);return lerp(fuge,(0,0,0),0*e)*(1-m)[...,None]+a*m[...,None]+light(h,relief)[...,None]+4*rng.normal(size=(N,N))[...,None]
a=steine(44,(116,110,96),(156,148,130),(98,94,66),3,1,20);save(a*(1+.05*fbm(4))[...,None],'geroell')
h=fbm(9)+.4*fbm(60);a=lerp((104,78,50),(150,120,82),.5+.3*fbm(7)+.12*fbm(80))+light(h,11)[...,None];p=Image.fromarray(np.clip(a,0,255).astype('uint8'));d=ImageDraw.Draw(p)
for i in range(420):x,y=rng.random(2)*(N-8)+4;r=1+rng.random()*2.4;c=int(120+rng.random()*50);d.ellipse([x-r+1,y-r+1,x+r+1,y+r+1],fill=(80,60,40));d.ellipse([x-r,y-r,x+r,y+r],fill=(c,c-8,c-22))
save(np.asarray(p).astype(float),'weg0')
save(steine(20,(150,138,114),(196,184,158),(96,84,62),3.5,.75,20),'weg1')
save(steine(34,(104,100,94),(150,144,134),(62,56,46),2.4,.55,22),'weg2')
def ziegelpfl(nx,ny,c1,c2,f):
    y,x=np.mgrid[:N,:N];r=y*ny//N;u=(x*nx/N+(r%2)*.5)%nx;q=u.astype(int);e=np.minimum(np.minimum(u%1,1-u%1)*N/nx,np.minimum((y*ny/N)%1,1-(y*ny/N)%1)*N/ny);t=rng.random((ny,nx))[r,q];m=np.clip(e/1.6,0,1);return np.array(f)*(1-m)[...,None]+lerp(c1,c2,t+.1*fbm(60))*m[...,None]+light(m,12)[...,None]
save(ziegelpfl(24,48,(112,96,86),(146,126,110),(70,60,54)),'weg3')
save(np.array((72,74,78))*(1+.05*fbm(5)+.05*rng.normal(size=(N,N)))[...,None]+light(fbm(90),3)[...,None],'weg4')
h=fbm(22,ax=1.7,ay=.75)+.45*fbm(70,ax=1.5,ay=.8);l=np.roll(h,-1,0)-np.roll(h,1,0);l/=l.std();b=fbm(3);save(np.stack([30+7*l+2*b,86+11*l+4*b,104+12*l+4*b],-1),'meer',88)
c=np.clip(1-np.abs(fbm(7)+.35*fbm(26))*3.4,0,1)**3;im=np.zeros((N,N,4));im[...,:3]=235;im[...,3]=c*120;Image.fromarray(im.astype('uint8')).save('/home/claude/spiel/tex/glanz.webp',quality=80)
# weicher, unregelmäßiger Fleck als Maske
for k in range(4):
    y,x=np.mgrid[:256,:256]/127.5-1;a=np.arctan2(y,x);r=np.hypot(x,y);n=fbm(6,n=256)*.055+fbm(26,n=256)*.045;v=np.clip((.86-r+n)/.17,0,1)*np.clip((1-r)/.06,0,1);im=np.zeros((256,256,4));im[...,3]=v*255;Image.fromarray(im.astype('uint8')).resize((256,128)).save(f'/home/claude/spiel/tex/fleck{k}.webp',lossless=True)
