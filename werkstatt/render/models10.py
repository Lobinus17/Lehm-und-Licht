# Piraten und Militär: Schiffe, Festung, Hütten, Kaserne, Soldaten
from lib import *
import lib,models4
from models import rumpf,segel,krug
from models2 import mensch,b3,k3,bogen
from models9 import zaun
def schwarz(x,y,z,h,w=.30):
    beam((x,y,z-6),(x,y,z+h+2),.012,'beam');mesh([(x,y,z+h),(x-w,y+.03,z+h-1),(x-w,y+.03,z+h-13),(x,y,z+h-13)],[(0,1,2,3)],'dark')
    ball(x-w*.5,y+.045,z+h-5.5,.045,'white',1.1,2);beam((x-w*.25,y+.05,z+h-10.5),(x-w*.75,y+.05,z+h-8),.010,'white',5);beam((x-w*.25,y+.05,z+h-8),(x-w*.75,y+.05,z+h-10.5),.010,'white',5)
def kanonen(x0,n,dx,y,z,mt='dark'):
    for i in range(n):
        for s in(-1,1):beam((x0+i*dx,s*y,z),(x0+i*dx,s*(y+.10),z+.5),.022,mt,8)
def pirat1():
    rumpf(.95,.28,13,'dbeam',bow=1);box(-.95,-.22,.42,.44,16,11,'dwood');box(.5,-.14,.28,.28,16,6,'dwood');kanonen(-.42,5,.2,.21,9)
    for s in(-.22,.20):box(-.96,s,.44,.02,27,4,'beam')
    beam((.12,0,2),(.12,0,86),.026,'beam');segel(.14,26,74,.48,'dark',.18);beam((-.42,0,2),(-.42,0,64),.022,'beam');segel(-.40,30,58,.34,'dark',.13);beam((.78,0,18),(1.2,0,36),.018,'beam')
    box(.17,-.05,.004,.10,46,10,'white');schwarz(.12,0,80,14);barrel(-.1,-.1,13);barrel(-.15,.08,13)
def pirat3():
    rumpf(1.05,.25,12,'rust',bow=.8);box(-.72,-.17,.9,.34,11,8,'dwood');box(-.15,-.14,.3,.28,19,9,'rust');kanonen(-.6,5,.25,.2,10)
    for x in(-.5,-.25):lathe(x,0,[(.065,19),(.055,46)],'dark',16);lathe(x,0,[(.058,40),(.058,43)],'red',16)
    beam((.55,0,10),(.55,0,58),.016,'beam');schwarz(.55,0,54,13);crate(.35,-.1,.18,11);beam((.62,0,15),(.92,0,18),.035,'dark',10);cyl(.62,0,.09,11,4,'iron')
def krieg1():
    rumpf(1.0,.2,9,'wood');beam((.9,0,3),(1.25,0,4),.035,'gold');beam((0,0,2),(0,0,60),.022,'beam');segel(.02,20,54,.42,'red',.14,'linen')
    for i in range(9):
        for s in(-1,1):beam((-.6+i*.14,s*.17,9),(-.66+i*.14,s*.45,0),.009,'beam',5);ball(-.6+i*.14,s*.185,11,.045,'gold' if i%2 else 'red',.9,2)
    box(-.85,-.1,.22,.2,9,9,'red');flag(0,0,58,12,'gold')
def krieg2():
    rumpf(1.0,.29,14,'wood',bow=1);box(-1.0,-.23,.42,.46,17,11,'ochre');box(-.62,-.215,1.2,.43,12.2,2.4,'white');kanonen(-.5,6,.19,.22,9.5);box(.5,-.14,.28,.28,17,6,'wood')
    beam((.18,0,2),(.18,0,92),.026,'beam');segel(.2,28,56,.50,'white',.17);segel(.2,58,80,.40,'white',.13);beam((-.42,0,2),(-.42,0,78),.024,'beam');segel(-.4,30,54,.40,'white',.14);segel(-.4,56,70,.30,'white',.1)
    box(.225,-.035,.004,.07,34,18,'blue');box(.225,-.13,.004,.26,40,6,'blue');beam((.8,0,19),(1.25,0,38),.018,'beam');flag(.18,0,92,12,'blue');flag(-.42,0,78,10,'blue')
def geschuetz(x,z,r=.12,l=.38,n=2,mt='steel',s=1):
    cyl(x,0,r,z,5,mt);box(x-.09,-.08,.2,.16,z+3,4,mt)
    for i in range(n):y=(i-(n-1)/2)*.07;beam((x+.05*s,y,z+5),(x+l*s,y,z+7.5),.018,'dark',8)
def krieg3():
    rumpf(1.2,.25,11,'iron',bow=.7);box(-1.0,-.18,1.75,.36,10,2.4,'wood');box(-.35,-.13,.55,.26,12,10,'steel');box(.02,-.12,.2,.24,22,8,'steel');box(.19,-.1,.02,.2,25,3,'bglass')
    for x in(-.28,-.08):lathe(x,0,[(.06,22),(.055,44)],'steel',16);lathe(x,0,[(.057,40),(.056,45)],'dark',16)
    geschuetz(.52,12);geschuetz(-.68,12,s=-1);kanonen(-.2,3,.16,.14,15);beam((.1,0,30),(.1,0,64),.013,'steel');flag(.1,0,62,11,'blue')
def krieg4():
    rumpf(1.35,.25,11,'steel',bow=.6);box(-1.15,-.19,2.0,.38,10,1.6,'panel');box(-.45,-.17,.75,.34,11.5,10,'steel');box(-.1,-.15,.38,.3,21,9,'steel');box(.24,-.14,.05,.28,25,3.4,'bglass');geschuetz(.68,11.5,.11,.36,1)
    for i in range(4):
        for j in(-.08,.05):box(-.72+i*.0,-.0,.0001,.0001,0,.01,'dark')
    box(-.36,-.09,.2,.18,21,13,'panel');lathe(.05,0,[(.05,30),(.03,48),(.012,64)],'steel',12);box(-.02,-.13,.05,.26,44,5,'panel');ball(-.62,0,14,.09,'white',1,2);cyl(-.95,0,.17,11.6,.4,'dark');box(-.99,-.02,.08,.04,12,.2,'white');box(-.99,-.1,.02,.2,12,.2,'white');box(-.93,-.1,.02,.2,12,.2,'white');beam((-1.2,0,11),(-1.2,0,32),.012,'steel');flag(-1.2,0,30,10,'blue')
def pfahl(p,q,h=22,n=9):
    for i in range(n+1):
        t=i/n;x=p[0]+(q[0]-p[0])*t;y=p[1]+(q[1]-p[1])*t;hh=h+R.random()*4;beam((x,y,0),(x,y,hh),.052,'dwood' if i%3 else 'wood',7);cone(x,y,.052,hh,5,'wood',7)
def wachturm(x,y,h=46):
    for a in(-.17,.17):
        for b in(-.17,.17):beam((x+a,y+b,0),(x+a*.85,y+b*.85,h),.028,'beam')
    box(x-.25,y-.25,.5,.5,h,2.5,'wood');zaun((x-.24,y+.24),(x+.24,y+.24),'beam',9,4)if 0 else None
    for p,q in(((-.24,.24),(.24,.24)),((.24,-.24),(.24,.24))):beam((x+p[0],y+p[1],h+9),(x+q[0],y+q[1],h+9),.013,'beam',5)
    for a,b in((-.22,-.22),(.22,-.22),(-.22,.22),(.22,.22)):beam((x+a,y+b,h),(x+a,y+b,h+19),.014,'beam')
    hip(x-.26,y-.26,.52,.52,h+19,12,'thatch',.07,5)
def fort():
    box(0,0,3,3,0,1,'soil')
    pfahl((.12,.12),(2.88,.12),24,20);pfahl((.12,.12),(.12,2.88),24,20)
    box(.75,.55,1.35,1.05,1,24,'stone');box(.65,.45,1.55,1.25,25,3,'ashlar')
    for i in range(6):box(.68+i*.26,1.58,.15,.12,28,6,'stone');box(2.08,.48+i*.2,.12,.12,28,6,'stone')
    box(1.05,.75,.75,.6,28,16,'dwood');gx(1.05,.75,.75,.6,44,14,'shingle','dwood',.08,5);schwarz(1.42,1.0,64,30,.46)
    door('l',1.2,1.6,.4,16,'dwood','ashlar',1);win('r',2.1,.85,11,.2,8,'lit','dark');win('r',2.1,1.2,11,.2,8,'lit','dark')
    wachturm(2.5,.5);wachturm(.5,2.45,38)
    pfahl((.12,2.88),(1.05,2.88),19,6);pfahl((1.95,2.88),(2.88,2.88),19,6);pfahl((2.88,.12),(2.88,2.88),19,18)
    for x in(1.05,1.95):beam((x,2.88,0),(x,2.88,32),.06,'beam')
    beam((1.0,2.88,30),(2.0,2.88,30),.04,'beam');ball(1.5,2.93,27,.07,'white',1.1,2)
    for x,y in((.8,2.2),(1.0,2.35),(2.3,2.0)):barrel(x,y,1)
    crate(2.2,2.3,.2,1);beam((1.6,2.1,5),(1.95,2.35,7),.06,'dark',12);cyl(1.62,2.12,.08,1,4,'wood')
    for a in range(5):b=a*1.257;beam((1.35+math.cos(b)*.12,1.95+math.sin(b)*.12,1),(1.35,1.95,7),.02,'beam',5)
    ball(1.35,1.95,6,.06,'lit',1.4,2)
def huette(v):
    box(.1,.1,1.8,1.8,0,.6,'soil')
    for x,y in((.35,.35),(1.55,.35),(.35,1.35),(1.55,1.35)):beam((x,y,0),(x,y,10),.035,'beam')
    box(.3,.3,1.3,1.1,8,2,'wood');box(.42,.42,1.05,.85,10,18,'wood' if v else 'dwood');(gx if v else gy)(.42,.42,1.05,.85,28,18,'thatch','dwood',.14,6)
    door('l',.75,1.28,.3,13,'dark','beam',10);win('r',1.48,.65,15,.26,8,'lit','beam');stairs(.72,1.4,.36,.42,0,9,4,'wood')
    if v:schwarz(1.75,.3,32,8,.24);barrel(1.6,1.65);barrel(1.42,1.75);crate(.2,1.6,.18)
    else:
        for a in(1.45,1.8):beam((a,1.6,0),(a,1.6,18),.015,'beam')
        beam((1.45,1.6,17),(1.8,1.6,17),.008,'linen',4);[box(1.5+i*.1,1.595,.05,.01,10,7,'silver' if 0 else 'panel') for i in range(3)];crate(.25,1.55,.2);sack(.5,1.75)
def kaserne():
    pave(0,0,3,3,'stone',1);box(.15,.15,2.7,.8,1,26,'ashlar');gx(.15,.15,2.7,.8,27,20,'tile','ashlar',.07,7)
    box(.15,.95,.8,1.7,1,22,'ashlar');gy(.15,.95,.8,1.7,23,17,'tile','ashlar',.07,7)
    for i in range(4):win('l',1.15+i*.42,.95,12,.2,9,'glass','white')
    door('l',2.4,.95,.32,16,'dwood','stone',1)
    for i in range(3):win('r',.95,1.15+i*.45,9,.2,9,'glass','white')
    box(2.38,.25,.56,.56,1,46,'stone')
    for i in range(3):
        for a,b in((2.38+i*.21,.75),(2.86,.27+i*.21)):box(a,b,.1,.08,47,6,'stone')
    flag(2.6,.55,50,28,'red')
    # Übungsplatz: Strohpuppen, Zielscheiben, Speerständer
    for i in range(3):
        x=1.35+i*.45;beam((x,2.4,1),(x,2.4,14),.022,'beam');beam((x-.13,2.4,10),(x+.13,2.4,10),.028,'thatch');ball(x,2.4,8,.075,'thatch',1.4,2);ball(x,2.4,16,.05,'linen',1,2)
    for i in range(2):x=1.3+i*.5;beam((x,1.35,1),(x,1.35,9),.016,'beam');beam((x,1.36,11),(x,1.40,11),.11,'white',16);beam((x,1.40,11),(x,1.415,11),.065,'red',16)
    for i in range(5):beam((2.55+i*.055,1.5,1),(2.58+i*.055,1.42,25),.009,'wood',5)
    beam((2.5,1.45,12),(2.85,1.45,12),.014,'beam');barrel(2.7,2.3,1);crate(2.5,2.6,.2,1);zaun((1.0,2.92),(2.95,2.92),'beam',9,9);zaun((2.95,1.0),(2.95,2.92),'beam',9,9)
def helm(hz,m,busch=None):
    k3(-.002,0,hz+.208,.037,m,1.05)
    if busch:
        for i in range(5):k3(-.03+i*.014,0,hz+.243-.004*abs(i-3),.013,busch,1.3,1)
def soldat(ph,e):
    hz=.185;q=math.sin(ph)*.02
    if e==0: # Pirat
        mensch(ph,'white','dark2',haar='dark',arm='halt');b3((0,0,.24),(0,0,.262),.044,'red');k3(-.002,0,.40,.034,'red',.9);b3((.05,.07,.25),(.16,.10+q,.38),.010,'panel',.004,6);b3((.03,-.055,.27),(.11,-.055,.27),.012,'dark')
    elif e==1:
        mensch(ph,'red','skin',arm='halt');helm(hz,'gold','red');b3((0,0,.25),(0,0,.31),.050,'gold');b3((.05,.065,.02),(.065+q,.065,.50),.008,'wood');b3((.065+q,.065,.49),(.068+q,.065,.55),.013,'panel',.002,6);s=ball(.055,-.06,.25/Z,.062,'red',1.35,2);k3(.105,-.06,.25,.02,'gold',1)
    elif e==2:
        mensch(ph,'blue','iron',arm='halt');helm(hz,'steel');b3((0,0,.24),(0,0,.32),.050,'steel');b3((.04,.07,.24),(.15,.085+q,.42),.010,'panel',.005,6);s=ball(.055,-.06,.25/Z,.058,'white',1.4,2);k3(.10,-.06,.25,.022,'blue',1)
    elif e==3:
        mensch(ph,'blue','white',arm='halt');lathe(0,0,[(.036,(hz+.21)/Z),(.036,(hz+.27)/Z),(0,(hz+.272)/Z)],'dark',14);b3((.034,0,hz+.215),(.055,0,hz+.212),.02,'dark');b3((.0,.05,.24),(.17,.05,.36+q),.011,'wood');b3((.08,.05,.30),(.25,.05,.42+q),.007,'iron');b3((.05,-.035,.32),(-.03,.035,.24),.010,'white')
    else:
        mensch(ph,'grn','grn',arm='halt');helm(hz,'moos' if 0 else 'grn');b3((0,0,.23),(0,0,.31),.050,'brn');b3((-.02,.03,.27),(.16,.03,.27+q),.013,'dark');b3((.05,.03,.24),(.05,.03,.20),.010,'dark');ball(-.055,0,.26/Z,.045,'brn',1.4,2)
D={}
for n,f in(('ps1',pirat1),('ps3',pirat3),('kr1',krieg1),('kr2',krieg2),('kr3',krieg3),('kr4',krieg4)):
    for d in range(8):D[f'{n}{d}_0']=(0,(105 if n in('ps1','kr2') else 88),f,(),d)
D['fort_0']=(3,125,fort,(),None);D['kaserne_0']=(3,100,kaserne,(),None);D['pirath0_0']=(2,70,huette,(0,),None);D['pirath1_0']=(2,70,huette,(1,),None)
lib.mats=models4.neu
if __name__=='__main__':
    O=lib.OUT;import schneelib
    want=lambda n:len(sys.argv)<2 or any(n.startswith(q) for q in sys.argv[1].split(','))
    for e in range(5):
        if want(f'so{e}'):
            R.seed(e);reset()
            try:lib.OUT=O;import models2;models2.OUT=O;bogen(f'so{e}',32,30,lambda ph:soldat(ph,e));print('OK fig',e,flush=True)
            except Exception:
                import traceback;print('FEHLER fig',e,traceback.format_exc()[-500:],flush=True)
    for art in('tag','nacht','schnee'):
        lib.NACHT=art=='nacht';lib.SAMPLES=40 if art!='schnee' else 24
        for n,(sz,H,f,a,d) in D.items():
            if not want(n) or art!='tag' and not sz and art=='schnee' and 0:continue
            R.seed(n[:3]);lib.NR.seed(n[:3]);reset()
            try:
                f(*a)
                if art=='nacht':nachtlicht()
                if art=='schnee':schneelib.weiss_alles()
                lib.OUT=O if art=='tag' else O+'/'+art;shoot(n,sz,H,rot=None if d is None else -d*math.pi/4,sc=2 if art=='tag' else 1);print('OK',art,n,flush=True)
            except Exception:
                import traceback;print('FEHLER',art,n,traceback.format_exc()[-500:],flush=True)
