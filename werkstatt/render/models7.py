# Am Fluss und auf dem Markt: Wassermühle, Wasserkraftwerk, Erntefest, Wintermarkt
from lib import *
import lib,models,models2,models4
from models import fach,krug,uhr
class Dreh:
    """Dreht alles, was im Block entsteht, um die Mitte der Grundfläche (Vierteldrehungen)"""
    def __init__(s,n,k):s.n,s.k=n,k
    def __enter__(s):s.alt=set(bpy.context.scene.collection.objects)
    def __exit__(s,*a):
        c=s.n/2;M=Matrix.Translation((c,-c,0))@Matrix.Rotation(-s.k*math.pi/2,4,'Z')@Matrix.Translation((-c,c,0))
        for o in bpy.context.scene.collection.objects:
            if o not in s.alt and o.type=='MESH':o.matrix_world=M@o.matrix_world
def rad(cx,cy,z,r,w,ph):
    n=10
    for s in(-w/2,w/2):
        for i in range(24):
            a=i/24*6.283;b=(i+1)/24*6.283
            beam((cx+math.cos(a)*r*.92,cy+s,z+math.sin(a)*r*.92/Z),(cx+math.cos(b)*r*.92,cy+s,z+math.sin(b)*r*.92/Z),.022,'dbeam',5)
        for i in range(5):
            a=ph+i/5*math.pi;beam((cx-math.cos(a)*r*.92,cy+s,z-math.sin(a)*r*.92/Z),(cx+math.cos(a)*r*.92,cy+s,z+math.sin(a)*r*.92/Z),.018,'wood',5)
    for i in range(n):
        a=ph+i/n*6.283;p=(math.cos(a),math.sin(a));V=[(cx+p[0]*r*.76,cy-w/2,z+p[1]*r*.76/Z),(cx+p[0]*r*.76,cy+w/2,z+p[1]*r*.76/Z),(cx+p[0]*r*1.06,cy+w/2,z+p[1]*r*1.06/Z),(cx+p[0]*r*1.06,cy-w/2,z+p[1]*r*1.06/Z)]
        mesh(V,[(0,1,2,3)],'wood')
    beam((cx,cy-.42,z),(cx,cy+w/2+.04,z),.04,'dbeam',8)
def muehle(seite,ph):
    # Rad an der Kante y=2, Drehung über die Seite
    with Dreh(2,seite):
        box(.28,.35,1.15,1.15,0,16,'stone');fach(.24,.31,1.23,1.23,16,18,3,3);rad(.95,1.86,13,.52,.24,ph*math.pi/15);box(.36,1.66,.10,.42,0,15,'stone');box(1.48,1.66,.10,.42,0,15,'stone')
        for x,y in((1.68,.5),(1.75,.78),(1.62,.95)):sack(x,y)
        barrel(1.72,1.25)
    b=(.24,.31,1.23,1.23) if seite in(0,) else {1:(.46,.24,1.23,1.23),2:(.53,.46,1.23,1.23),3:(.31,.53,1.23,1.23)}[seite]
    (gx if seite%2==0 else gy)(*b,34,30,'shingle','plaster',.11,8);chim(b[0]+.35,b[1]+.4,46,22,.14,'stone')
    if seite!=0:door('l',b[0]+.45,b[1]+b[3]-.03,.3,16)
    if seite!=3:win('r',b[0]+b[2],b[1]+.35,6,.2,8,'glass','beam')
def wasser(seite):
    with Dreh(3,seite):
        box(0,0,3,3,0,2,'concrete');box(.3,.25,2.3,1.35,2,30,'concrete');box(.25,.2,2.4,1.45,32,3,'panel')
        # Wehr und Auslässe an der Wasserkante
        box(.15,2.05,2.7,.5,2,14,'concrete');box(.15,2.0,2.7,.6,16,2,'panel')
        for i in range(3):
            x=.4+i*.82;box(x,2.5,.55,.1,0,11,'dark');box(x+.02,2.56,.5,.5,0,3.5,'white');box(x+.1,2.05,.34,.2,18,9,'teal');beam((x+.27,2.15,27),(x+.27,2.15,34),.02,'steel')
        for i in range(12):beam((.18+i*.24,2.58,18),(.18+i*.24,2.58,24),.009,'steel')
        beam((.18,2.58,24),(2.82,2.58,24),.011,'steel')
        for i in range(3):cyl(.62+i*.8,.8,.24,35,6,'teal','panel');cyl(.62+i*.8,.8,.15,41,3,'steel')
        for i in range(5):box(.42+i*.44,1.60,.30,.012,10,13,'bglass')
        for i in range(5):box(.42+i*.44,.238,.30,.012,10,13,'bglass')
        for i in range(2):box(2.6,.45+i*.55,.012,.36,10,13,'bglass');box(.288,.45+i*.55,.012,.36,10,13,'bglass')
    for x,y in((.2,.2),(2.8,.2)):beam((x,y,2),(x,y,62),.028,'steel',r2=.015);beam((x-.16,y,52),(x+.16,y,52),.012,'steel')
def girl(a,b,z,n=9,mt='lit',c=None):
    for i in range(n):
        t=(i+.5)/n;zz=z-math.sin(t*math.pi)*5;m=(mt if c is None else c[i%len(c)]);ball(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,zz,.028,m,1.2,1)
def ernte():
    models2.markt();P=((.12,.12),(2.88,.12),(2.88,2.88),(.12,2.88))
    for x,y in P:beam((x,y,1),(x,y,40),.02,'beam')
    for i in range(4):girl(P[i],P[(i+1)%4],39,11,c=['red','yellow','teal'])
    # Erntekranz auf dem Brunnenmast
    beam((1.5,1.5,20),(1.5,1.5,66),.03,'wood')
    for i in range(22):a=i/22*6.283;ball(1.5+math.cos(a)*.34,1.5+math.sin(a)*.34,56,.075,['thatch','wheat','berry','leaf2'][i%4],1,1,.3,i)
    for i in range(8):a=i/8*6.283;beam((1.5,1.5,65),(1.5+math.cos(a)*.34,1.5+math.sin(a)*.34,57),.011,['red','yellow','teal','linen'][i%4],5)
    for x,y in((.55,1.95),(.35,1.8),(1.2,2.62),(2.5,.95)):box(x,y,.30,.22,1.4,9,'thatch')
    box(.42,1.86,.28,.22,10.4,8,'thatch')
    for i,(x,y) in enumerate(((1.35,2.45),(1.5,2.52),(1.42,2.62),(2.42,1.05),(.75,2.1),(.86,2.02),(1.95,2.72))):ball(x,y,4,.075,'terra',.8,2,.08,i);beam((x,y,8),(x+.02,y,11),.012,'leaf2',4)
def winter():
    models2.markt()
    # Tanne in der Mitte
    cyl(1.5,1.5,.36,1.4,9,'wood');beam((1.5,1.5,9),(1.5,1.5,24),.05,'log')
    for z,r_,h in((18,.52,26),(34,.42,24),(50,.31,22),(64,.2,18)):
        g=np.random.default_rng(int(z));n=2600;t=g.random(n)**.6;a=g.random(n)*6.283;rr=r_*t;lib.leaves(np.stack([1.5+np.cos(a)*rr,1.5+np.sin(a)*rr,(z+h*(1-t)-3*t)*Z],1),.03,'leaf',.5)
    for i in range(46):
        z=20+i*1.25;q=max(.05,.53*(1-(z-18)/66));a=i*2.4;ball(1.5+math.cos(a)*q,1.5+math.sin(a)*q,z,.03,['lit','gold','lit','red'][i%4],1.2,1)
    ball(1.5,1.5,86,.07,'gold',1.3,2);P=((.12,.12),(2.88,.12),(2.88,2.88),(.12,2.88))
    for x,y in P:beam((x,y,1),(x,y,38),.018,'dbeam');ball(x,y,39,.05,'lit',1.2,2)
    for i in range(4):girl(P[i],P[(i+1)%4],38,13)
    for p in P:girl(p,(1.5,1.5),46,9)
    for x,y in((1.25,2.7),(2.62,2.05)):cyl(x,y,.12,1.4,7,'iron');ball(x,y,10,.08,'glow',.9,2)
    for i in range(3):box(1.9+i*.16,2.75,.12,.12,1.4,5+i%2*2,['red','teal','gold'][i])
D={}
for s in range(4):
    for p in range(3):D[f'muehle{s}{p}_0']=(2,85,muehle,(s,p))
    D[f'wasser{s}_0']=(3,85,wasser,(s,))
D['ernte_0']=(3,85,ernte,());D['winter_0']=(3,105,winter,())
lib.mats=models4.neu
if __name__=='__main__':
    O=lib.OUT;import schneelib
    for art in('tag','nacht','schnee'):
        lib.NACHT=art=='nacht';lib.SAMPLES=40 if art!='schnee' else 24
        for n,(sz,H,f,a) in D.items():
            if len(sys.argv)>1 and not any(n.startswith(q) for q in sys.argv[1].split(',')):continue
            R.seed(n[:5]);lib.NR.seed(n[:5]);reset()
            try:
                f(*a)
                if art=='nacht':nachtlicht()
                if art=='schnee':schneelib.weiss_alles()
                lib.OUT=O if art=='tag' else O+'/'+art;shoot(n,sz,H,sc=2 if art=='tag' else 1);print('OK',art,n,flush=True)
            except Exception:
                import traceback;print('FEHLER',art,n,traceback.format_exc()[-600:],flush=True)
