# Nebenzentren der Stadtteile, Antike bis Moderne
from lib import *
import lib,models,models2,models4
from models import fach,krug,uhr
def stand(x,y,w,d,a,b='linen',h=17):
    for u in(0,1):
        for v in(0,1):beam((x+u*w,y+v*d,0),(x+u*w,y+v*d,h+(4 if v==0 else 0)),.015,'beam')
    n=6
    for i in range(n):
        q=w/n;mesh([(x-.03+i*q*1.05,y-.05,h+5),(x-.03+(i+1)*q*1.05,y-.05,h+5),(x-.03+(i+1)*q*1.05,y+d+.09,h-2),(x-.03+i*q*1.05,y+d+.09,h-2)],[(0,1,2,3)],a if i%2 else b)
    box(x+.04,y+d*.45,w-.08,d*.45,0,7,'wood')
    for i in range(7):ball(x+.1+(w-.2)*i/6,y+d*.68,8.2,.032,['berry','wheat','leaf2'][i%3],1,2)
def n1():
    pave(0,0,3,3,'slab',1);box(.4,.35,1.55,1.2,0,34,'plaster');box(.36,.31,1.63,1.28,33,2,'marble');hip(.4,.35,1.55,1.2,35,22,'tile',.12,7)
    # Säulengang vor dem Haus
    box(.4,1.55,1.55,.5,0,2,'marble')
    for i in range(5):col(.5+i*.337,1.95,2,20,.045)
    box(.36,1.88,1.63,.16,22,3,'marble');slope((.33,2.12,24),(2.02,2.12,24),(2.02,1.53,33),(.33,1.53,33),'tile',5)
    door('l',1.02,1.56,.3,18,'dwood','marble');wins(.4,.35,1.55,1.2,24,0,3,.14,8,'dark','beam');win('r',1.95,.6,8,.18,9,'dark','beam');win('r',1.95,1.1,8,.18,9,'dark','beam')
    # Laufbrunnen, Marktstand, Amphoren
    lathe(2.45,.62,[(.3,0),(.3,8),(.25,8),(.25,5),(0,5)],'marble',26);cyl(2.45,.62,.25,5,1.2,'water');lathe(2.45,.62,[(.05,5),(.04,17),(.12,19),(.1,20)],'marble',16);ball(2.45,.62,21,.05,'water',.8,2)
    stand(2.05,2.1,.72,.45,'red');stand(1.05,2.42,.72,.35,'teal')
    for a in((.3,2.35),(.45,2.5),(.27,2.62)):krug(*a,1)
    flag(2.3,1.35,0,42,'teal');bush(.2,.2,.13,'leaf',260);bush(2.8,1.6,.12,'leaf',240)
def n2():
    pave(0,0,3,3,'stone',1);box(.4,.4,1.75,1.25,0,24,'ashlar')
    # offene Lauben im Erdgeschoss
    for i in range(4):
        x=.5+i*.42;lathe(x+.14,1.66,[(.15,0),(.15,13),(.1,18),(0,20)],'dark',18)
    fach(.34,.34,1.87,1.37,24,26,4,3);wins(.34,.34,1.87,1.37,32,4,3,.17,11,'glass','beam');gx(.34,.34,1.87,1.37,50,36,'tile','plaster',.12,8)
    # Dachreiter mit Glocke
    box(1.12,.88,.3,.3,78,13,'wood');hip(1.12,.88,.3,.3,91,22,'copper',.05,5);ball(1.27,1.19,84,.05,'gold',1,2)
    chim(.65,.8,62,32,.16,'brick');door('l',1.74,1.66,.26,18,'dwood','stone')
    stand(2.1,2.15,.74,.45,'red');stand(1.1,2.3,.74,.45,'ochre')
    lathe(2.55,.8,[(.26,0),(.26,11),(.2,11),(.2,7),(0,7)],'stone',22);cyl(2.55,.8,.2,7,1,'water')
    for y in(.55,1.05):beam((2.55,y,0),(2.55,y,32),.02,'beam')
    gx(2.28,.5,.54,.6,31,11,'shingle','wood',.03,3)
    barrel(.25,2.2);barrel(.42,2.32);crate(.2,2.5,.18);sack(.55,2.62);bush(2.8,1.75,.13,'leaf',260);flag(2.05,1.85,0,56,'red')
def n3():
    pave(0,0,3,3,'slab',1);box(.27,.37,2.0,1.4,0,5,'stone');box(.3,.4,1.94,1.34,5,46,'brick')
    for z in(9,31):wins(.3,.4,1.94,1.34,z,5,4,.17,14,'glass','white',.12)
    box(.25,.35,2.04,1.44,27,2,'ashlar');box(.23,.33,2.08,1.48,51,3,'ashlar');hip(.3,.4,1.94,1.34,54,20,'slate',.05,6,.3)
    # Uhrturm
    box(1.55,1.3,.62,.62,0,84,'brick');box(1.51,1.26,.70,.70,62,2.4,'ashlar');uhr('l',1.86,1.92,73,.17);uhr('r',2.17,1.61,73,.17);box(1.5,1.25,.72,.72,84,3,'ashlar');hip(1.55,1.3,.62,.62,87,30,'copper',.05,7);ball(1.86,1.61,119,.045,'gold',1.6,2)
    door('l',.95,1.74,.34,21,'dwood','ashlar');box(.85,1.74,.54,.32,24,2,'iron');win('l',1.75,1.92,34,.22,16,'glass','white')
    stand(2.15,2.2,.7,.42,'teal','white');stand(.3,2.3,.7,.42,'red','white')
    for x in(1.35,2.75):
        beam((x,2.5,0),(x,2.5,27),.013,'iron');ball(x,2.5,28,.04,'lit',1.2,2)
    lathe(2.62,.75,[(.28,0),(.28,5),(.24,5),(.24,3),(0,3)],'ashlar',26);cyl(2.62,.75,.24,3,1,'water');lathe(2.62,.75,[(.05,3),(.04,14),(.1,16)],'iron',14)
    tree(2.65,1.45,.36,'l2');bush(.2,1.95,.12,'leaf',240)
def n4():
    pave(0,0,3,3,'concrete',1);box(.35,.35,1.35,1.35,0,4,'concrete')
    for i in range(6):
        z=4+i*13;box(.38,.38,1.29,1.29,z,11.4,'bglass');box(.33,.33,1.39,1.39,z+11.4,1.7,'panel')
    for i in range(9):
        u=.36+i*.165;box(u,1.68,.02,.035,4,78,'panel');box(1.68,u,.035,.02,4,78,'panel')
    box(.6,.6,.7,.6,83,7,'panel')
    for i in range(3):box(.42+i*.4,1.32,.34,.26,84,1.2,'dark')
    # Markthalle mit begrüntem Dach
    box(1.85,.5,.95,1.5,0,15,'bglass');box(1.78,.43,1.09,1.64,15,2.2,'panel');box(1.84,.49,.97,1.52,17,1,'soil')
    for mt,s in(('leaf',1),('leaf2',2)):
        g=np.random.default_rng(s);P=np.stack([1.87+g.random(2600)*.91,.52+g.random(2600)*1.46,(18.5+g.random(2600)**2*5)*Z],1);leaves(P,.03,mt,.3)
    door('l',.8,1.72,.42,13,'bglass','panel');box(.65,1.7,.75,.4,16,1.4,'panel')
    stand(.35,2.3,.72,.42,'teal','white',15);cyl(1.55,2.45,.27,1,3,'panel');cyl(1.55,2.45,.24,3.4,1,'water')
    for i in range(6):
        a=i*1.047;beam((1.55+math.cos(a)*.14,2.45+math.sin(a)*.14,4),(1.55+math.cos(a)*.10,2.45+math.sin(a)*.10,15),.01,'white',5)
    tree(2.3,2.45,.4,'l2');tree(2.75,2.65,.34,'l2');beam((.2,2.1,0),(.2,2.1,24),.012,'steel');ball(.2,2.1,25,.035,'lit',1,2)
D={f'n{i}_0':(3,H,f,()) for i,(H,f) in {1:(95,n1),2:(140,n2),3:(145,n3),4:(115,n4)}.items()}
lib.mats=models4.neu
if __name__=='__main__':
    lib.SAMPLES=40
    for n,(sz,H,f,a) in D.items():
        R.seed(n);reset()
        try:f(*a);shoot(n,sz,H);print('OK',n,flush=True)
        except Exception:
            import traceback;print('FEHLER',n,traceback.format_exc()[-600:],flush=True)
