# Nachbarvölker: Varnen (Holz), Sahiren (weiße Kuppeln), Lianer (geschwungene Dächer), Weidauer (Fachwerk)
from lib import *
import lib,models4
from models import rumpf,segel,krug
from models2 import mensch,b3,k3,bogen
from models9 import zaun,blumen,laterne
from models10 import helm
# ---- Varnen
def drache(x,y,z,s=1):
    beam((x,y,z),(x,y+.10*s,z+9),.018,'dwood',6);ball(x,y+.11*s,z+10,.028,'gold',1,1)
def v00(gr=0):
    pave(0,0,2,2,'soil',.5)
    box(.22,.35,1.5,1.05,0,5,'stone')
    for i in range(6):beam((.24,1.42,6.5+i*2.6),(1.72,1.42,6.5+i*2.6),.030,'wood',8);beam((1.73,.36,6.5+i*2.6),(1.73,1.42,6.5+i*2.6),.030,'wood',8)
    box(.26,.38,1.44,1.0,5,17,'dwood');gx(.22,.35,1.5,1.07,22,32,'thatch','dwood',.13,6)
    door('l',.80,1.45,.32,15,'dwood','beam',2);win('l',.36,1.45,12,.18,7,'lit','beam');win('l',1.36,1.45,12,.18,7,'lit','beam')
    lathe(.55,.7,[(.09,40),(.08,60)],'stone',10)
    for i in range(3):
        for j in range(3-i):beam((1.80,.45+j*.13+i*.065,3+i*5),(1.97,.45+j*.13+i*.065,3+i*5),.055,'wood',9)
    barrel(.2,1.75);crate(1.5,1.65,.18)
def v01():
    pave(0,0,2,2,'soil',.5);box(.3,.3,1.3,1.3,0,4,'stone');box(.35,.35,1.2,1.2,4,20,'wood')
    for i in range(7):beam((.33,1.56,5+i*2.8),(1.56,1.56,5+i*2.8),.026,'beam' if i%2 else 'wood',7)
    gy(.35,.35,1.2,1.2,24,34,'shingle','dwood',.16,6);door('l',.80,1.57,.30,14,'red','beam',2);win('r',1.57,.7,12,.22,8,'lit','beam');win('l',.86,1.57,34,.16,7,'lit','beam')
    beam((1.75,1.75,0),(1.75,1.75,26),.05,'dwood',8);cone(1.75,1.75,.08,26,8,'dwood',8);sack(.25,1.75);bush(1.8,.4,.13,'leaf',200)
def v0p():
    pave(0,0,3,3,'stone',1);box(.25,.45,2.4,1.55,1,8,'stone');box(.32,.52,2.26,1.4,9,24,'dwood')
    for i in range(8):beam((.34+i*.32,1.96,9),(.34+i*.32,1.96,33),.04,'wood',9)
    gx(.28,.46,2.34,1.54,33,30,'shingle','dwood',.16,7);gx(.62,.66,1.66,1.14,52,28,'shingle','dwood',.12,6);box(1.15,.95,.6,.56,70,16,'dwood');hip(1.12,.92,.66,.62,86,26,'shingle',.10,5);beam((1.45,1.23,110),(1.45,1.23,124),.015,'gold')
    box(1.05,1.9,.8,.5,1,7,'stone');gy(1.05,1.75,.8,.68,30,20,'shingle','dwood',.1,5)
    for x in(1.09,1.81):beam((x,2.38,8),(x,2.38,31),.045,'red',9)
    door('l',1.27,1.97,.36,20,'red','gold',1);stairs(1.2,2.4,.5,.42,0,8,4,'stone')
    for x in(.5,2.3):win('l',x,1.99,18,.2,9,'lit','beam')
    for x,y in((.35,2.55),(2.55,2.55)):beam((x,y,0),(x,y,18),.03,'iron',8);lathe(x,y,[(.05,18),(.10,22),(.09,24)],'iron',10);ball(x,y,26,.06,'lit',1.4,2)
    for x,y in((.18,1.2),(2.8,1.2)):beam((x,y,0),(x,y,58),.02,'beam');mesh([(x,y,57),(x,y+.32,56),(x,y+.32,30),(x,y+.16,24),(x,y,30)],[(0,1,2,3,4)],'blue')
# ---- Sahiren
def zinne(x,y,w,d,z,n=5,mt='white'):
    for i in range(n):box(x+i*w/n+.02,y+d-.05,w/n*.55,.05,z,4,mt);box(x+w-.05,y+i*d/n+.02,.05,d/n*.55,z,4,mt)
def palme(x,y,h=34):
    beam((x,y,0),(x+.05,y-.02,h),.030,'wood',8);g=np.random.default_rng(int(x*99+y*7))
    for i in range(11):
        a=i*.571+g.random()*.2;X,Y=x+.05,y-.02
        for k in range(5):t=k/5;u=(k+1)/5;f=lambda t:(X+math.cos(a)*.36*t,Y+math.sin(a)*.36*t,h+6*math.sin(t*2.4)-9*t*t*t);beam(f(t),f(u),.022*(1.25-t),'leaf',5)
def v10():
    pave(0,0,2,2,'slab',.8);box(.2,.25,1.1,1.2,1,27,'white');zinne(.2,.25,1.1,1.2,28);box(1.3,.55,.5,.9,1,17,'linen');zinne(1.3,.55,.5,.9,18,3)
    dome(.72,.82,.36,28,'teal');ball(.72,.82,54,.03,'gold',1.4,1);door('l',.6,1.45,.3,16,'teal','gold',1)
    for x in(.3,1.05):win('l',x,1.45,16,.14,9,'lit','teal')
    win('r',1.8,.85,8,.2,7,'lit','teal');mesh([(1.35,1.46,16),(1.8,1.46,16),(1.8,1.80,11),(1.35,1.80,11)],[(0,1,2,3)],'red');beam((1.36,1.8,0),(1.36,1.8,11),.012,'beam');beam((1.79,1.8,0),(1.79,1.8,11),.012,'beam');krug(.25,1.75,1);krug(.42,1.8,.8);palme(1.75,.25,30)
def v11():
    pave(0,0,2,2,'slab',.8);box(.25,.25,1.4,.75,1,34,'linen');zinne(.25,.25,1.4,.75,35,6,'linen');box(.25,1.0,.75,.6,1,19,'white');zinne(.25,1.0,.75,.6,20,4)
    for i in range(3):win('l',.36+i*.42,1.0,24,.18,8,'lit','teal')
    door('l',.48,1.6,.26,14,'dwood','teal',1);win('r',1.0,1.2,8,.2,8,'lit','teal');box(1.12,1.12,.72,.62,1,2,'marble');box(1.17,1.17,.62,.52,2.4,.8,'water');palme(1.72,1.82,36);palme(1.1,1.85,26)
    for i,m in enumerate(('red','teal','ochre')):mesh([(1.68,.32+i*.2,36),(1.68,.48+i*.2,36),(1.72,.48+i*.2,20),(1.72,.32+i*.2,20)],[(0,1,2,3)],m)
def v1p():
    pave(0,0,3,3,'marble',1);box(.3,.3,2.2,1.9,1,26,'white');zinne(.3,.3,2.2,1.9,27,9);box(.75,.65,1.3,1.2,27,14,'linen');lathe(1.4,1.25,[(.52,41),(.52,46)],'gold',30);dome(1.4,1.25,.52,46,'gold');beam((1.4,1.25,82),(1.4,1.25,94),.014,'gold');ball(1.4,1.25,95,.03,'gold',1,1)
    for x,y in((.18,.18),(2.18,.18),(.18,1.88),(2.18,1.88)):box(x,y,.44,.44,1,42,'white');zinne(x,y,.44,.44,43,3);flag(x+.22,y+.2,56,13,'teal')
    for x in(.82,1.98):dome(x,1.9,.2,27,'teal')
    box(1.1,2.2,.6,.12,1,24,'teal');door('l',1.24,2.33,.32,18,'dwood','gold',1)
    for x in(.62,.88,1.80,2.06):win('l',x,2.2,13,.14,10,'lit','teal')
    for i in range(4):win('r',2.5,.5+i*.4,13,.16,10,'lit','teal')
    box(.95,2.5,.9,.36,1,1.6,'slab');box(1.0,2.54,.8,.28,1.8,.8,'water')
    for x,y in((.35,2.65),(2.6,2.65),(2.8,.6)):palme(x,y,34)
# ---- Lianer: geschwungenes Dach
def schwung(cx,cy,w,d,z,h,mt='teal',ov=.22,first=None):
    n=9;L=[]
    for k in range(n+1):
        t=k/n;s=1-t;q=s**1.0;zz=z+h*(t**1.75);a=(w/2+ov)*(.16+.84*q) if not first else (w/2+ov)*q+first*t;b=(d/2+ov)*(.03+.97*q);L.append((a,b,zz))
    V=[];F=[];m=8
    for a,b,zz in L:
        for (x0,y0),(x1,y1) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
            for i in range(m):
                t=i/m;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;e=(abs(x)*abs(y))**5;V.append((cx+x*a,cy+y*b,zz+e*7*(1-(zz-z)/h)))
    r=4*m
    for k in range(n):
        for i in range(r):F.append((k*r+i,k*r+(i+1)%r,(k+1)*r+(i+1)%r,(k+1)*r+i))
    F.append(tuple(n*r+i for i in range(r)));F.append(tuple(reversed(range(r))));mesh(V,F,mt)
    a,b,zz=L[-1];beam((cx-a-.04,cy,zz+1),(cx+a+.04,cy,zz+1),.028,'gold',8)
    a,b,zz=L[0]
    for x in(-1,1):
        for y in(-1,1):ball(cx+x*a,cy+y*b,zz+7,.026,'gold',1,1)
def pavillon(x,y,w,d,z,h,n=4,wand='white'):
    box(x+.06,y+.06,w-.12,d-.12,z,h,wand)
    for i in range(n):beam((x+i*w/(n-1),y+d,z),(x+i*w/(n-1),y+d,z+h),.030,'red',9)
    for i in range(1,3):beam((x+w,y+d-i*d/2,z),(x+w,y+d-i*d/2,z+h),.030,'red',9)
    beam((x,y+d,z+h-1),(x+w,y+d,z+h-1),.022,'gold',6);beam((x+w,y,z+h-1),(x+w,y+d,z+h-1),.022,'gold',6)
def lampion(x,y,z,s=.045):ball(x,y,z,s,'red',.95,2);ball(x,y,z-s/Z*.2,s*.55,'lit',1,1)
def v20():
    pave(0,0,2,2,'slab',.8);box(.18,.22,1.5,1.25,1,4,'stone');pavillon(.3,.34,1.25,1.0,5,19);schwung(.925,.84,1.25,1.0,24,26,'teal')
    door('l',.78,1.29,.30,15,'dwood','red',5);win('l',.42,1.29,13,.2,8,'lit','red');win('l',1.2,1.29,13,.2,8,'lit','red');win('r',1.5,.7,13,.24,8,'lit','red');lampion(.62,1.42,20);lampion(1.22,1.42,20)
    tree(1.75,1.72,.24,'l1');bush(.25,1.75,.12,'berry',160)
def v21():
    pave(0,0,2,2,'slab',.8);box(.25,.2,1.35,1.2,1,3,'stone');pavillon(.32,.28,1.2,1.05,4,17);schwung(.92,.8,1.2,1.05,21,9,'teal',.2,.5);pavillon(.52,.44,.8,.72,31,13,3);schwung(.92,.8,.8,.72,44,20,'teal',.18)
    door('l',.76,1.28,.30,13,'red','gold',4);win('l',.8,1.12,36,.22,7,'lit','red');win('r',1.28,.7,36,.2,7,'lit','red');lampion(.5,1.45,17);lampion(1.4,1.45,17)
    for i in range(9):x=1.72+(i%3)*.08;y=.35+(i//3)*.1;beam((x,y,0),(x+.02,y,24+i%4*3),.012,'leaf2',5)
    g=np.random.default_rng(3);leaves(np.stack([1.65+g.random(500)*.3,.25+g.random(500)*.4,(12+g.random(500)*20)*Z],1),.03,'leaf2',.4);barrel(.25,1.78)
def v2p():
    pave(0,0,3,3,'slab',1);box(.25,.25,2.3,2.0,1,8,'stone');stairs(1.15,2.25,.5,.45,0,9,5,'marble')
    c=(1.4,1.25)
    for w,z,h in((1.75,9,20),(1.30,38,16),(.92,62,13),(.6,83,11)):
        d=w*.88;pavillon(c[0]-w/2,c[1]-d/2,w,d,z,h,5 if w>1 else 3);schwung(*c,w,d,z+h,9 if w>.7 else 18,'teal',.24 if w>1 else .18,None if w<.7 else w*.36)
        for x in(-w/2-.12,w/2+.12):lampion(c[0]+x,c[1]+d/2+.12,z+h-4,.04)
    lathe(*c,[(.05,110),(.03,114),(.05,117),(.01,123)],'gold',12);door('l',1.23,2.03,.34,17,'dwood','gold',9);[win('l',x,2.03,17,.22,9,'lit','red') for x in(.65,.92,1.66,1.94)]
    for x in(.35,2.45):beam((x,2.75,0),(x,2.75,30),.045,'red',9)
    beam((.2,2.75,27),(2.6,2.75,27),.035,'red',8);beam((.12,2.75,33),(2.68,2.75,33),.05,'teal',8);tree(2.72,.5,.3,'l1');tree(2.75,1.7,.26,'l1')
# ---- Weidauer
def fach(x,y,w,d,z,h,n=4):
    box(x,y,w,d,z,h,'linen')
    for i in range(n+1):beam((x+i*w/n,y+d,z),(x+i*w/n,y+d,z+h),.022,'beam',5);beam((x+w,y+i*d/n,z),(x+w,y+i*d/n,z+h),.022,'beam',5)
    for q in(z+.5,z+h/2,z+h-.5):beam((x,y+d,q),(x+w,y+d,q),.020,'beam',5);beam((x+w,y,q),(x+w,y+d,q),.020,'beam',5)
    beam((x,y+d,z),(x+w/n,y+d,z+h/2),.016,'beam',5);beam((x+w,y+d,z),(x+w-w/n,y+d,z+h/2),.016,'beam',5)
def v30():
    pave(0,0,2,2,'soil',.5);box(.2,.35,1.5,1.0,0,3,'stone');fach(.24,.38,1.42,.94,3,17,5);gx(.24,.38,1.42,.94,20,30,'thatch','ochre',.16,8);door('l',.8,1.32,.28,14,'teal','beam',3)
    for x in(.4,1.28):win('l',x,1.32,9,.2,7,'lit','white')
    lathe(.5,.62,[(.09,38),(.08,58)],'brick',4);blumen(.2,1.55,.5,.3,14,3);blumen(1.2,1.55,.6,.3,14,5,('red','yellow'));zaun((.1,1.93),(1.9,1.93),'white',8,10)
def v31():
    # Windmühle
    pave(0,0,2,2,'soil',.5);lathe(.95,.95,[(.52,0),(.50,8),(.36,52),(.34,54)],'white',18);lathe(.95,.95,[(.53,0),(.52,7)],'stone',18);lathe(.95,.95,[(.40,54),(.36,60),(.18,72),(0,78)],'shingle',18);door('l',.82,1.44,.26,14,'teal','beam',1);win('l',.87,1.36,30,.15,8,'lit','white')
    c=(.95,1.42,58);beam((.95,.95,60),c,.04,'beam',8)
    for i in range(4):
        a=.5+i*math.pi/2;u=(math.cos(a),math.sin(a));v=(-u[1],u[0]);e=(c[0]+u[0]*.80,c[1]+.02,c[2]+u[1]*.80/Z);beam(c,e,.018,'beam',5)
        q=lambda s,t:(c[0]+u[0]*s+v[0]*t,c[1]+.03,c[2]+(u[1]*s+v[1]*t)/Z);mesh([q(.18,.02),q(.80,.02),q(.80,.20),q(.18,.20)],[(0,1,2,3)],'linen')
        for k in range(5):s=.18+k*.155;beam(q(s,0),q(s,.2),.008,'beam',4)
    for x,y in((1.6,1.6),(1.78,1.45),(1.72,1.75)):sack(x,y)
    barrel(.25,1.7);crate(.2,.3,.2)
def v3p():
    pave(0,0,3,3,'slab',1);box(.3,.4,2.3,1.5,1,18,'brick');fach(.26,.36,2.38,1.58,19,17,8);gx(.26,.36,2.38,1.58,36,36,'tile','linen',.12,7)
    for x in(.45,.85,1.75,2.15):win('l',x,1.95,25,.2,8,'lit','white')
    for i in range(6):
        if i!=3:win('l',.42+i*.36,1.91,5,.2,10,'lit','stone')
    box(1.12,1.5,.62,.72,1,58,'linen');fach(1.10,1.48,.66,.76,37,24,3);cyl(1.43,2.255,.001,48,1,'white');beam((1.43,2.25,50),(1.43,2.28,50),.17,'white',22);beam((1.43,2.285,50),(1.43,2.29,57),.012,'dark',4);beam((1.43,2.285,50),(1.51,2.29,50),.012,'dark',4)
    hip(1.10,1.48,.66,.76,61,34,'copper',.08,5);ball(1.43,1.86,97,.03,'gold',1.4,1);door('l',1.27,2.23,.32,19,'dwood','stone',1);win('l',1.33,2.25,30,.2,8,'lit','white')
    cyl(.55,2.55,.2,1,6,'stone');cyl(.55,2.55,.15,7,.6,'water');beam((.55,2.55,1),(.55,2.55,20),.02,'stone');tree(2.65,2.5,.32,'l2');blumen(1.95,2.3,.4,.4,16,7);laterne(1.0,2.65);laterne(1.85,2.75)
# ---- Schiff und Wache
def vschiff():
    rumpf(1.0,.28,13,'ochre',bow=1);box(-1.0,-.23,.45,.46,16,12,'red');box(-1.03,-.26,.51,.52,28,1.6,'gold');box(.55,-.13,.28,.26,16,5,'red')
    for x,h,w in((.18,74,.44),(-.42,56,.32)):
        beam((x,0,2),(x,0,h),.024,'beam')
        for i in range(5):z0=22+i*(h-28)/5;z1=z0+(h-28)/5-.8;a=w*(1-.06*i);b=w*(1-.06*(i+1));mesh([(x-.2,-a,z0),(x+.2,a,z0),(x+.2,b,z1),(x-.2,-b,z1)],[(0,1,2,3)],'teal' if i%2 else 'white');beam((x-.2,-a,z0),(x+.2,a,z0),.010,'beam',5)
    flag(.18,0,74,12,'gold');crate(-.15,-.1,.2,12);barrel(.4,.05,12);sack(-.1,.12,12)
def wache(ph):
    q=math.sin(ph)*.02;mensch(ph,'ochre','teal',arm='halt');helm(.185,'copper','white');b3((0,0,.24),(0,0,.31),.050,'teal');b3((.05,.065,.02),(.065+q,.065,.50),.008,'wood');b3((.065+q,.065,.49),(.068+q,.065,.55),.012,'panel',.002,6);ball(.055,-.06,.25/Z,.058,'white',1.35,2);k3(.105,-.06,.25,.022,'teal',1)
D={}
for v in range(4):
    D[f'v{v}p_0']=(3,130,globals()[f'v{v}p'],None);D[f'v{v}0_0']=(2,95 if v==0 else 85,globals()[f'v{v}0'],None);D[f'v{v}1_0']=(2,105,globals()[f'v{v}1'],None)
for d in range(8):D[f'vs{d}_0']=(0,92,vschiff,d)
lib.mats=models4.neu
if __name__=='__main__':
    O=lib.OUT;import schneelib,traceback
    want=lambda n:len(sys.argv)<2 or any(n.startswith(q) for q in sys.argv[1].split(','))
    if want('so5'):
        reset();import models2;models2.OUT=O
        try:bogen('so5',32,30,wache);print('OK fig',flush=True)
        except Exception:print('FEHLER fig',traceback.format_exc()[-500:],flush=True)
    for art in('tag','nacht','schnee'):
        lib.NACHT=art=='nacht';lib.SAMPLES=40 if art!='schnee' else 24
        for n,(sz,H,f,d) in D.items():
            if not want(n) or len(sys.argv)>2 and art!='tag':continue
            R.seed(n[:3]);lib.NR.seed(n[:3]);reset()
            try:
                f()
                if art=='nacht':nachtlicht()
                if art=='schnee':schneelib.weiss_alles()
                lib.OUT=O if art=='tag' else O+'/'+art;shoot(n,sz,H,rot=None if d is None else -d*math.pi/4,sc=2 if art=='tag' else 1);print('OK',art,n,flush=True)
            except Exception:print('FEHLER',art,n,traceback.format_exc()[-500:],flush=True)
