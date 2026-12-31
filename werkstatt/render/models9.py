# Leuchtturm, Park, Denkmal, Vorgärten und Straßenschmuck
from lib import *
import lib,models4
from models import krug
def zaun(p,q,mt='linen',h=9,n=7):
    for i in range(n+1):
        t=i/n;x=p[0]+(q[0]-p[0])*t;y=p[1]+(q[1]-p[1])*t;beam((x,y,0),(x,y,h),.011,mt,5)
    for z in(h*.4,h*.8):beam((*p,z),(*q,z),.009,mt,5)
def blumen(x,y,w,d,n=26,s=0,cols=('berry','yellow','white','red')):
    g=np.random.default_rng(s+1);P=np.stack([x+g.random(n*26)*w,y+g.random(n*26)*d,(.5+g.random(n*26)**2*5)*Z],1);leaves(P,.024,'leaf2',.5)
    for i in range(n):ball(x+g.random()*w,y+g.random()*d,5+g.random()*2.5,.021,cols[int(g.random()*len(cols))],1,1)
def hecke(x,y,w,d,h=9,s=0):
    box(x+.02,y+.02,w-.04,d-.04,0,h-1,'soil');g=np.random.default_rng(s+7);n=int(5200*(w+d)*(w+d)/2+1800);P=np.stack([x+g.random(n)*w,y+g.random(n)*d,g.random(n)*h*Z],1);leaves(P,.028,'leaf',.3)
def bank(x,y,mt='wood'):
    box(x,y,.34,.10,4,1.2,mt);box(x,y-.03,.34,.02,6,5,mt)
    for u in(.03,.29):box(x+u,y,.02,.09,0,4,'dark')
def laterne(x,y,h=26,mt='iron'):beam((x,y,0),(x,y,h),.012,mt);ball(x,y,h+1,.038,'lit',1.2,2)
# Antike
def g10():blumen(.12,.15,.7,.28,20,1);blumen(.12,.55,.7,.28,18,2,('white','yellow'));lathe(.86,.5,[(.05,0),(.09,6),(.05,12),(.07,14)],'terra',14)
def g11():
    for i in range(3):
        for j in range(2):box(.14+i*.25,.16+j*.38,.2,.3,0,1.5,'soil');blumen(.15+i*.25,.17+j*.38,.18,.28,3,i*3+j,('leaf2','berry'))
    krug(.9,.85,1);krug(.8,.93,.8)
def g12():pave(.15,.15,.7,.7,'slab',.8);col(.5,.5,.8,22,.07);ball(.5,.5,30,.10,'marble',1.2,2);blumen(.2,.68,.6,.14,10,4)
def g13():tree(.5,.45,.42,'l2');bank(.3,.78,'marble')
def g14():barrel(.25,.35);barrel(.42,.28);crate(.62,.3,.2);sack(.3,.65);sack(.45,.72);krug(.78,.7,1);krug(.68,.8,.9)
# Mittelalter
def g20():
    zaun((.08,.08),(.92,.08),'wood');zaun((.92,.08),(.92,.92),'wood');zaun((.08,.92),(.92,.92),'wood')
    for i in range(4):box(.16+i*.18,.18,.12,.62,0,1.6,'soil');blumen(.17+i*.18,.2,.10,.58,5,i,('berry','leaf2','yellow'))
def g21():
    cyl(.5,.5,.2,0,9,'stone');cyl(.5,.5,.15,9,.6,'water')
    for s in(-1,1):beam((.5+s*.2,.5,0),(.5+s*.2,.5,24),.02,'beam')
    gx(.27,.3,.46,.4,23,10,'shingle','wood',.03,2);blumen(.1,.75,.3,.16,7,9)
def g22():
    box(.12,.2,.6,.35,4,8,'wood');sack(.25,.36,12);sack(.42,.4,12)
    for x in(.24,.62):beam((x,.58,5),(x,.62,5),.09,'dwood',14)
    beam((.72,.3,7),(.95,.3,2),.012,'beam');beam((.72,.48,7),(.95,.48,2),.012,'beam');barrel(.3,.82);crate(.55,.78,.16)
def g23():tree(.45,.42,.46,'l2');blumen(.6,.65,.32,.26,12,5);bank(.12,.82)
def g24():
    for x in(.12,.88):beam((x,.45,0),(x,.45,26),.016,'beam')
    beam((.12,.45,25),(.88,.45,25),.005,'linen',4)
    for i,m in enumerate(('linen','teal','white','red')):x=.2+i*.17;mesh([(x,.45,25),(x+.13,.45,25),(x+.13,.47,13),(x,.47,13)],[(0,1,2,3)],m)
    bush(.25,.82,.10,'leaf',160);bush(.75,.8,.11,'leaf2',160)
# Industrie
def g30():
    for a,b in(((.06,.06),(.94,.06)),((.94,.06),(.94,.94)),((.06,.94),(.94,.94))):zaun(a,b,'iron',10,11)
    blumen(.14,.14,.68,.2,16,3,('red','white'));blumen(.14,.68,.68,.18,16,6,('yellow','white'));bush(.5,.5,.17,'leaf',420)
def g31():pave(.05,.05,.9,.9,'slab',.8);laterne(.18,.2);bank(.36,.3);bank(.36,.75);tree(.8,.52,.32,'l2')
def g32():
    for i in range(3):crate(.2+i*.2,.25,.18)
    crate(.3,.26,.17,11);barrel(.75,.65);barrel(.6,.75);barrel(.8,.82);box(.12,.6,.36,.28,0,5,'dark')
def g33():hecke(.06,.06,.88,.14,10,1);hecke(.80,.2,.14,.72,10,2);blumen(.12,.3,.6,.55,30,8,('red','berry','white'))
def g34():pave(.05,.05,.9,.9,'stone',.8);cyl(.5,.5,.3,.8,4,'ashlar');cyl(.5,.5,.25,4.6,.7,'water');lathe(.5,.5,[(.05,4),(.035,14),(.12,16),(.02,18)],'iron',14)
# Moderne
def g40():hecke(.06,.06,.88,.12,8,3);hecke(.06,.82,.88,.12,8,4);blumen(.12,.26,.76,.18,16,3,('white','berry'));bank(.32,.55,'wood')
def auto(x,y,mt,q=0):
    box(x,y,.62,.27,2,5.5,mt);box(x+.12,y+.025,.34,.22,7.5,5,'bglass');box(x+.14,y+.035,.30,.20,12.3,.8,mt)
    for u in(.12,.48):
        for v in(-.005,.255):beam((x+u,y+v,3.2),(x+u,y+v+.02,3.2),.055,'dark',12)
def g41():box(0,0,1,1,0,.5,'dark');auto(.18,.12,'red');auto(.18,.58,'white');[box(.08,.02+i*.47,.84,.02,.5,.2,'white') for i in range(3)]
def g42():box(.08,.08,.84,.84,0,3,'panel');box(.12,.12,.76,.76,3,.6,'soil');tree(.5,.45,.42,'l2');blumen(.16,.66,.68,.18,14,7)
def g43():
    box(.03,.03,.94,.94,0,.6,'concrete');cyl(.5,.5,.32,.6,1.5,'panel');cyl(.5,.5,.29,2.1,.6,'water')
    for i in range(5):a=i*1.257;beam((.5+math.cos(a)*.13,.5+math.sin(a)*.13,2),(.5+math.cos(a)*.13,.5+math.sin(a)*.13,15),.01,'white',5)
def g44():
    box(.04,.04,.92,.92,0,.5,'concrete');laterne(.15,.15,30,'steel')
    for i in range(3):
        x=.3+i*.2
        for v in(.3,.62):beam((x-.01,v,4),(x+.01,v,4),.075,'dark',14)
        beam((x,.3,4),(x,.45,10),.01,'teal',5);beam((x,.62,4),(x,.45,10),.01,'teal',5);beam((x,.45,10),(x,.6,11),.01,'dark',5)
# Bauten
def turm():
    box(0,0,2,2,0,3,'stone')
    g=np.random.default_rng(5)
    for i in range(16):ball(.1+g.random()*1.8,.1+g.random()*1.8,3,.10+.07*g.random(),'rock',.7,1,.25,i)
    V=[(.42,3),(.42,8),(.36,9),(.33,36),(.30,64),(.28,86)];lathe(1,.95,V,'white',30)
    for a,b,r1,r2 in((24,42,.345,.326),(60,76,.306,.29)):lathe(1,.95,[(r1,a),(r2,b)],'red',30)
    cyl(1,.95,.38,86,3,'ashlar')
    for i in range(14):a=i/14*6.283;beam((1+math.cos(a)*.36,.95+math.sin(a)*.36,89),(1+math.cos(a)*.36,.95+math.sin(a)*.36,95),.008,'iron',5)
    cyl(1,.95,.18,89,13,'glass');cyl(1,.95,.10,90,11,'lit');dome(1,.95,.23,102,'copper');ball(1,.95,114,.03,'gold',1.5,2)
    door('l',.86,1.32,.24,16,'dwood','ashlar',3);win('l',.93,1.30,34,.12,9,'glass','dark')
    box(.12,1.2,.55,.5,3,14,'white');gx(.12,1.2,.55,.5,17,10,'tile','white',.05,4);win('l',.28,1.70,7,.16,6,'glass','teal')
def denkmal():
    pave(0,0,2,2,'marble',1);box(.35,.35,1.3,1.3,1,3,'ashlar');box(.5,.5,1,1,4,3,'ashlar');box(.68,.68,.64,.64,7,20,'marble');box(.62,.62,.76,.76,27,2.5,'ashlar')
    # Figur mit erhobenem Arm und Fackel
    lathe(1,1,[(.17,29.5),(.13,40),(.10,47),(.12,54),(.05,58)],'copper',18);ball(1,1,62,.065,'copper',1.15,2);beam((1.06,1,54),(1.17,1,68),.028,'copper');lathe(1.17,1,[(.02,67),(.045,72)],'gold',10);ball(1.17,1,74,.04,'lit',1.5,1);beam((.93,1,54),(.86,1.08,44),.028,'copper')
    for x,y in((.2,.2),(1.8,.2),(.2,1.8),(1.8,1.8)):lathe(x,y,[(.05,1),(.10,5),(.06,9)],'marble',14);bush(x,y,.11,'leaf2',200)if 0 else ball(x,y,10,.09,'leaf',1,2,.2)
    for i in range(4):blumen([.4,1.35,.4,1.35][i],[.4,.4,1.35,1.35][i],.24,.24,8,i,('red','yellow'))
D={}
for e in(1,2,3,4):
    for v in range(5):
        if f'{e}{v}' in('44','11','23','42','32'):continue  # passt nicht mehr in sechs Bögen
        D[f'gar{e}{v}_0']=(1,45,globals()[f'g{e}{v}'],())
D['turm_0']=(2,125,turm,());D['denkmal_0']=(2,85,denkmal,())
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
                import traceback;print('FEHLER',art,n,traceback.format_exc()[-400:],flush=True)
