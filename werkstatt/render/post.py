import glob,json,os,numpy as np
from PIL import Image
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';os.makedirs(S+'bild',exist_ok=True);M={};RECT={};FG={};tot=0
for f in sorted(glob.glob(S+'render/out/*.json')):
    n=os.path.basename(f)[:-5];j=json.load(open(f));a=np.asarray(Image.open(f[:-4]+'png').convert('RGBA')).astype(float);al=a[...,3];w=a.shape[1]
    al=np.clip((al-16)*255/239,0,255);dark=(a[...,:3].max(-1)<40)&(al<235);al=np.where(dark,al*.82,al)
    k=70 if j.get('n') else 1;fade=np.clip((w-1-np.arange(w))/k,0,1)[None];al=np.where(dark,al*fade,al)
    c=a[...,:3]*np.array([1.05,1.0,.93]);sch=(a[...,:3].max(-1)<34)&(a[...,3]<250);c=np.where(sch[...,None],c*.4+np.array([13,18,30]),c);al=np.where(sch,al*.93,al);g=c.mean(-1,keepdims=True);c=g+(c-g)*.96
    if 'fig' in j:
        o=Image.fromarray(np.dstack([np.clip(c,0,255),al]).astype('uint8'),'RGBA');FG[n[2:]]=(o,j);continue
    o=Image.fromarray(np.dstack([np.clip(c,0,255),al]).astype('uint8'),'RGBA');b=o.getchannel('A').point(lambda v:255 if v>3 else 0).getbbox();b=(b[0]//2*2,b[1]//2*2,(b[2]+1)//2*2,(b[3]+1)//2*2);o=o.crop(b);o.save(S+f'bild/{n}.webp',quality=86,method=6);tot+=os.path.getsize(S+f'bild/{n}.webp');RECT[n]=(b,a.shape[1],a.shape[0]);M[n]=[round(j['ox']-b[0]/2,2),round(j['oy']-b[1]/2,2),(b[2]-b[0])/2,(b[3]-b[1])/2,j['n']]
open(S+'bilder.js','w').write('// Bildname: [Ankerpunkt x, y, Breite, Höhe, Größe in Kacheln]\nconst BILD='+json.dumps(M,separators=(',',':'))+';\n');print(len(M),tot//1024,'KB')
