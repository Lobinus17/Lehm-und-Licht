# packt alle Bilder in Bögen zu 2048 x 2048
import json,glob,os
from PIL import Image
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';src=open(S+'render/post.py').read().replace("quality=86,method=6","lossless=True,method=0");exec(src)
B=2048;IM={n:Image.open(S+f'bild/{n}.webp').convert('RGBA') for n in M};IM.update({'#'+n:o for n,(o,j) in FG.items()})
L=sorted(IM,key=lambda n:-IM[n].height);bg=[]  # Regale je Bogen
F={}
for n in L:
    i=IM[n];w,h=(i.width+13)//4*4,(i.height+13)//4*4;ok=False
    for k,(c,reg) in enumerate(bg):
        for r in reg:
            if r[2]+w<=B+10 and h<=r[1]:c.paste(i,(r[2],r[0]));pos=(k,r[2],r[0]);r[2]+=w;ok=True;break
        if ok:break
        y=sum(r[1] for r in reg)
        if y+h<=B+10:c.paste(i,(0,y));reg.append([y,h,w]);pos=(k,0,y);ok=True;break
    if not ok:c=Image.new('RGBA',(B,B));c.paste(i,(0,0));bg.append((c,[[0,h,w]]));pos=(len(bg)-1,0,0)
    if n[0]=='#':j=FG[n[1:]][1];F[n[1:]]=[*pos,j['cw'],j['ch'],j['ox'],j['oy'],j['fr'],j['sc']]
    else:M[n]+=list(pos)
for f in glob.glob(S+'bild/*'):os.remove(f)
for k,(i,reg) in enumerate(bg):i.crop((0,0,B,min(B,(sum(r[1] for r in reg)+1)//2*2))).save(S+f'bild/bogen{k}.webp',quality=88,method=4);print(k,os.path.getsize(S+f'bild/bogen{k}.webp')//1024,'KB')
# Nachtlicht: gleiche Lage wie der Tagbogen, halbe Größe
NB=[Image.new('RGB',(B//2,B//2)) for _ in bg]
for n in M:
    f=S+f'render/out/nacht/{n}.png'
    if not os.path.exists(f):continue
    b,w,h=RECT[n];i=np.asarray(Image.open(f).convert('RGB')).astype(float);i=np.clip((i-5)*1.05,0,255)*np.array([1,.86,.62]) if not n.startswith(('h6','fusion','elektro','uni','z4','n4','wasser')) else np.clip((i-3)*1.05,0,255)
    i=i[b[1]//2:b[3]//2,b[0]//2:b[2]//2];H,W=i.shape[:2];e=np.minimum(np.minimum(np.arange(W),W-1-np.arange(W))[None],np.minimum(np.arange(H),H-1-np.arange(H))[:,None]);i=i*np.clip(e/14,0,1)[...,None] if W>60 else i
    k,x,y=M[n][5:8];NB[k].paste(Image.fromarray(i.astype('uint8')),(x//2,y//2))
for k,i in enumerate(NB):i.crop((0,0,B//2,min(B//2,(sum(r[1] for r in bg[k][1])+3)//4*2))).save(S+f'bild/nacht{k}.webp',quality=82,method=6);print('nacht',k,os.path.getsize(S+f'bild/nacht{k}.webp')//1024,'KB')
def feld(n,z):
    # reife Halme gelten im Winter als verschneit
    if not n.startswith(('farm','feld','korn')):return z
    import numpy as np
    d=np.asarray(Image.open(S+f'render/out/{n}.png').convert('RGBA').resize(z.size,Image.LANCZOS)).astype(float);a=np.asarray(z).copy()
    r,g,b,al=[d[...,i] for i in range(4)];H,W=r.shape;y=np.arange(H)[:,None]/H
    m=(al>120)&(r>g*1.08)&(g>b*1.55)&(r>70)
    l=np.clip(95+(r*.5+g*.5)*.62,0,235)
    for i in range(3):a[...,i]=np.where(m,np.maximum(a[...,i],l),a[...,i])
    return Image.fromarray(a)
# Schnee: ebenso, ein Grauwert je Bildpunkt
SB=[Image.new('L',(B//2,B//2)) for _ in bg]
for n in M:
    f=S+f'render/out/schnee/{n}.png'
    if not os.path.exists(f):continue
    b,w,h=RECT[n];q=Image.open(f).convert('RGBA');z=Image.new('RGBA',q.size,(0,0,0,255));z.alpha_composite(q);z=feld(n,z);i=z.convert('L').crop((b[0]//2,b[1]//2,b[2]//2,b[3]//2));k,x,y=M[n][5:8];SB[k].paste(i,(x//2,y//2))
for k,i in enumerate(SB):i.crop((0,0,B//2,min(B//2,(sum(r[1] for r in bg[k][1])+3)//4*2))).save(S+f'bild/schnee{k}.webp',quality=80,method=6);print('schnee',k,os.path.getsize(S+f'bild/schnee{k}.webp')//1024,'KB')
open(S+'bilder.js','w').write('// Bildname: [Ankerpunkt x, y, Breite, Höhe, Größe in Kacheln, Bogen, Lage x, y]; Figur: [Bogen, x, y, Zellbreite, Zellhöhe, Anker x, y, Schritte, Schärfe]\nconst BOGEN=%d,BILD=%s,\nFIGUR=%s;\n'%(len(bg),json.dumps(M,separators=(',',':')),json.dumps(F,separators=(',',':'))))
