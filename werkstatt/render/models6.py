# Bahn: Lok, Waggon, Stadtbahn und Haltestellen
from lib import *
import lib,models4
from models import uhr
def rad(x,r=.085,mt='dark'):
    for s in(-1,1):beam((x,s*.135,r/Z*.95),(x,s*.175,r/Z*.95),r,mt,18);beam((x,s*.17,r/Z*.95),(x,s*.182,r/Z*.95),r*.4,'steel',10)
def lok():
    box(-.62,-.15,1.24,.30,7,4,'dark');beam((-.12,0,18),(.56,0,18),.135,'iron',26);beam((.55,0,18),(.585,0,18),.12,'dark',26);beam((.58,0,18),(.60,0,18),.05,'steel',14)
    for x in(.05,.25,.45):beam((x,0,18),(x+.025,0,18),.141,'gold',26)
    box(-.6,-.18,.5,.36,10,24,'teal');box(-.65,-.215,.60,.43,34,2.6,'slate');box(-.52,-.186,.30,.372,20,9,'lit');box(-.61,-.12,.52,.24,21,8,'lit')
    cyl(.44,0,.05,24,14,'dark');cyl(.44,0,.07,36,4,'dark');dome(.2,0,.065,27,'gold');dome(0,0,.05,27,'dark')
    box(.62,-.17,.04,.34,5,6,'red');ball(.6,0,26,.04,'lit',1.2,2)
    for s in(-1,1):beam((.6,s*.1,9),(.68,s*.1,9),.022,'steel');beam((-.3,s*.187,8),(.38,s*.187,8),.013,'steel',5)
    for x in(-.32,-.02,.28):rad(x,.1,'red')
    rad(.5,.06,'red')
def waggon():
    box(-.6,-.15,1.2,.30,6,3,'dark');box(-.6,-.17,1.2,.34,9,20,'red');box(-.6,-.174,1.2,.348,13,1.2,'gold');box(-.63,-.20,1.26,.40,29,2.4,'slate');box(-.55,-.12,1.1,.24,31.4,2.4,'slate')
    for i in range(6):box(-.54+i*.185,-.176,.135,.352,18,8,'lit' if i%3 else 'glass')
    box(-.61,-.07,1.22,.14,10,16,'dwood')
    for x in(-.42,-.27,.27,.42):rad(x,.065)
def bahnkopf():
    box(-.62,-.14,1.1,.28,3,4,'dark');box(-.62,-.17,1.12,.34,5,8,'teal');box(-.62,-.17,1.12,.34,13,15,'white')
    V=[(.5,-.17,5),(.5,.17,5),(.5,.17,28),(.5,-.17,28),(.67,-.13,5),(.67,.13,5),(.67,.13,13),(.67,-.13,13),(.56,-.15,27),(.56,.15,27)]
    mesh(V,[(4,5,6,7),(0,4,7,8,3),(1,2,9,6,5),(3,8,9,2)],'white');mesh([(.672,-.12,13.5),(.672,.12,13.5),(.572,.135,25.5),(.572,-.135,25.5)],[(0,1,2,3)],'bglass')
    for i in range(4):box(-.58+i*.27,-.174,.22,.348,15,8.5,'lit' if i%2 else 'bglass')
    box(-.60,-.13,1.0,.26,28,2.4,'panel');box(-.3,-.1,.45,.2,30.4,2,'steel')
    for s in(-1,1):ball(.67,s*.09,9,.025,'lit',1,2)
def bahnmitte():
    box(-.62,-.14,1.24,.28,3,4,'dark');box(-.6,-.17,1.2,.34,5,8,'teal');box(-.6,-.17,1.2,.34,13,15,'white');box(-.64,-.13,1.28,.26,6,20,'dark')
    for i in range(4):box(-.55+i*.285,-.174,.235,.348,15,8.5,'lit' if i%2 else 'bglass')
    for x in(-.12,):box(x,-.176,.24,.352,6,18,'bglass')
    box(-.58,-.13,1.16,.26,28,2.4,'panel');beam((-.1,0,30),(.12,0,40),.012,'steel');beam((.12,0,40),(0,0,49),.012,'steel');beam((0,-.13,49),(0,.13,49),.012,'dark')
def halt3():
    pave(0,0,2,2,'slab',3);box(.2,.2,1.1,.85,3,26,'ybrick');box(.17,.17,1.16,.91,28,2,'ashlar');gx(.2,.2,1.1,.85,30,24,'slate','ybrick',.1,7);chim(.45,.45,40,20,.13,'brick')
    wins(.2,.2,1.1,.85,10,3,2,.17,13,'glass','ashlar',.4);door('l',.62,1.05,.26,18,'dwood','ashlar',3);uhr('l',.75,1.06,40,.1)
    # Bahnsteigdach
    for x in(.25,1.0,1.75):beam((x,1.75,3),(x,1.75,24),.02,'iron');beam((x,1.75,18),(x,1.5,25),.012,'iron')
    slope((.08,1.92,23),(1.92,1.92,23),(1.92,1.28,29),(.08,1.28,29),'copper',4)
    box(1.45,.35,.36,.12,3,5,'wood');crate(1.55,.8,.18);crate(1.7,.95,.15);barrel(1.5,1.02,3)
    beam((1.85,1.1,3),(1.85,1.1,30),.014,'iron');ball(1.85,1.1,31,.045,'lit',1.2,2);box(.5,1.93,1,.03,24,5,'white');beam((.12,1.12,3),(.12,1.12,30),.014,'iron');ball(.12,1.12,31,.045,'lit',1.2,2)
def halt4():
    pave(0,0,2,2,'concrete',3);box(0,1.86,2,.07,3,.5,'white')
    for x in(.3,1.0,1.7):beam((x,1.0,3),(x,1.0,30),.022,'steel')
    box(.12,.55,1.76,1.1,30,2,'panel');box(.18,.61,1.64,.98,32,1,'soil');g=np.random.default_rng(3);P=np.stack([.2+g.random(6000)*1.6,.63+g.random(6000)*.94,(33+g.random(6000)**2*4)*Z],1);leaves(P,.026,'leaf2',.3)
    box(.25,.7,1.5,.03,6,20,'bglass');box(.45,.85,.45,.13,3,5,'dwood');box(1.1,.85,.45,.13,3,5,'dwood');box(1.5,1.35,.13,.1,3,16,'teal')
    box(.22,1.62,.05,.05,3,44,'steel');box(.13,1.58,.24,.1,36,11,'teal');box(.7,1.5,.6,.04,22,6,'lit')
    for a in((.25,.25),(1.75,.25)):tree(*a,.32,'l2')
D={}
for d in range(8):D[f'zl{d}_0']=(0,75,lok,d);D[f'zk{d}_0']=(0,75,bahnkopf,d)
for d in range(4):D[f'zw{d}_0']=(0,75,waggon,d);D[f'zm{d}_0']=(0,75,bahnmitte,d)
D['halt3_0']=(2,75,halt3,None);D['halt4_0']=(2,60,halt4,None)
lib.mats=models4.neu
if __name__=='__main__':
    O=lib.OUT;import schneelib
    for art in('tag','nacht','schnee'):
        lib.NACHT=art=='nacht';lib.SAMPLES=40 if art!='schnee' else 24
        for n,(sz,H,f,d) in D.items():
            if len(sys.argv)>1 and not any(n.startswith(q) for q in sys.argv[1].split(',')):continue
            R.seed(n[:2]);lib.NR.seed(n[:2]);reset()
            try:
                f()
                if art=='nacht':nachtlicht()
                if art=='schnee':schneelib.weiss_alles()
                lib.OUT=O if art=='tag' else O+'/'+art;shoot(n,sz,H,rot=None if d is None else -d*math.pi/4,sc=2 if art=='tag' else 1);print('OK',art,n,flush=True)
            except Exception:
                import traceback;print('FEHLER',art,n,traceback.format_exc()[-500:],flush=True)
