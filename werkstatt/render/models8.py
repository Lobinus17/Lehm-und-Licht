# Lastkähne und Flusshafen
from lib import *
import lib,models4
from models import rumpf,segel,krug
from models7 import Dreh
def kahn1():
    rumpf(.62,.17,6,'wood',bow=.6);beam((.18,0,3),(.18,0,42),.018,'beam');segel(.18,14,36,.26,'linen',.10)
    for x,y in((-.35,-.06),(-.22,.05),(-.36,.07),(-.1,-.05)):sack(x,y,5)
    crate(-.12,.0,.12,5);barrel(.36,.0,5);box(-.62,-.07,.13,.14,6,8,'dwood')
def kahn3():
    rumpf(.72,.18,8,'iron',bow=.6);box(-.66,-.12,.3,.24,8,11,'wood');box(-.68,-.14,.34,.28,19,1.6,'slate');box(-.62,-.124,.09,.248,11,5,'lit');lathe(-.28,0,[(.05,8),(.045,28)],'red',16);lathe(-.28,0,[(.047,25),(.047,29)],'dark',16)
    box(-.14,-.13,.68,.26,8,3,'dark')
    for i in range(5):ball(-.06+i*.13,(i%2-.5)*.06,11,.085,'dark',.6,1,.14,i)
def kahn4():
    rumpf(.80,.18,8,'teal',bow=.5);box(-.74,-.13,.26,.26,8,12,'white');box(-.725,-.134,.23,.268,14,4,'lit');box(-.76,-.15,.30,.30,20,1.5,'panel');beam((-.6,0,21),(-.6,0,33),.01,'steel')
    for i,(x,z,m) in enumerate(((-.42,8,'red'),(-.12,8,'white'),(.18,8,'blue'),(-.27,15,'teal'),(.05,15,'red'))):box(x,-.12,.28,.24,z,7,m)
def krahn(x,y,h,mt):
    beam((x,y,3),(x,y,h),.045,mt);beam((x,y,h),(x+.08,y+.72,h+10),.03,mt);beam((x,y,h*.55),(x+.05,y+.42,h+5),.02,mt);beam((x+.08,y+.7,h+10),(x+.08,y+.7,13),.008,'dark');crate(x+.0,y+.62,.15,6)
def hafen(alt,seite):
    m='wood' if alt else 'concrete'
    with Dreh(2,seite):
        box(0,0,2,2,0,2,'stone' if alt else 'concrete');box(-.0,1.55,2,.62,2,2.4,m)
        for i in range(6):beam((.12+i*.35,2.14,-3),(.12+i*.35,2.14,8 if i%2 else 5),.035,'log' if alt else 'steel')
        krahn(1.55,1.45,36,'beam' if alt else 'steel')
        for x,y in((.2,1.68),(.42,1.75),(.3,1.9)):barrel(x,y,4.4) if alt else crate(x,y,.17,4.4)
        for x,y in((.8,1.7),(1.0,1.82)):sack(x,y,4.4) if alt else crate(x,y,.2,4.4)
    b={0:(.2,.2,1.05,1.0),1:(.72,.18,1.05,1.0),2:(.75,.72,1.05,1.0),3:(.2,.75,1.05,1.0)}[seite]
    box(*b,2,20,'wood' if alt else 'brick');(gx if seite%2==0 else gy)(*b,22,20,'shingle' if alt else 'slate','wood' if alt else 'brick',.1,7)
    if seite!=0:door('l',b[0]+.3,b[1]+b[3],.42,14)
    if seite!=3:win('r',b[0]+b[2],b[1]+.35,9,.24,8,'glass','beam' if alt else 'white')
    if seite in(0,3):(win('r',b[0]+b[2],b[1]+.3,9,.24,8,'glass','white') if seite==0 else None)
    beam((1.9,.12,2),(1.9,.12,26),.013,'iron');ball(1.9,.12,27,.042,'lit',1.2,2)
D={}
for k,f in((1,kahn1),(3,kahn3),(4,kahn4)):
    for d in range(8):D[f'kahn{k}{d}_0']=(0,70,f,(),d)
for s in range(4):D[f'flussa{s}_0']=(2,70,hafen,(1,s),None);D[f'flussn{s}_0']=(2,70,hafen,(0,s),None)
lib.mats=models4.neu
if __name__=='__main__':
    O=lib.OUT;import schneelib
    for art in('tag','nacht','schnee'):
        lib.NACHT=art=='nacht';lib.SAMPLES=40 if art!='schnee' else 24
        for n,(sz,H,f,a,d) in D.items():
            if len(sys.argv)>1 and not any(n.startswith(q) for q in sys.argv[1].split(',')):continue
            R.seed(n[:5]);lib.NR.seed(n[:5]);reset()
            try:
                f(*a)
                if art=='nacht':nachtlicht()
                if art=='schnee':schneelib.weiss_alles()
                lib.OUT=O if art=='tag' else O+'/'+art;shoot(n,sz,H,rot=None if d is None else -d*math.pi/4,sc=2 if art=='tag' else 1);print('OK',art,n,flush=True)
            except Exception:
                import traceback;print('FEHLER',art,n,traceback.format_exc()[-500:],flush=True)
