# Werft und weitere Schiffstypen: große Frachter (gs) und schnelle Kriegsschiffe (lk)
from lib import *
import lib,models4
from models import rumpf,segel,krug
from models8 import krahn
from models10 import kanonen,geschuetz
def tau(a,b):beam(a,b,.004,'beam',4)
def gs1():
    rumpf(1.02,.31,13,'wood',bow=1);box(-1.0,-.2,.34,.4,15,11,'dwood');gx(-1.0,-.2,.34,.4,26,7,'tile','dwood',.04,4)
    beam((.05,0,2),(.05,0,70),.028,'beam');segel(.07,22,62,.52,'linen',.17,'ochre');beam((.62,0,6),(1.08,0,40),.018,'beam');segel(.88,18,34,.24,'linen',.08);tau((.05,0,70),(-.9,0,18));tau((.05,0,70),(.95,0,18))
    for x,y in((-.45,-.12),(-.32,.1),(-.5,.08),(.3,-.1),(.42,.08),(.28,.12)):krug(x,y,1.1,13)
    crate(-.25,-.16,.18,13);sack(.5,-.1,13)
def gs2():
    rumpf(1.22,.36,17,'wood',bow=1);box(-1.2,-.29,.5,.58,20,12,'dwood');box(-1.2,-.27,.32,.54,32,9,'wood');box(.62,-.2,.36,.4,20,9,'dwood');box(-.75,-.265,1.4,.53,15,2.2,'ochre')
    for i in range(4):box(-1.215,-.2+i*.11,.02,.06,24,5,'glass')
    for x,h,w in((.12,100,.6),(-.62,80,.42),(.75,76,.4)):
        beam((x,0,2),(x,0,h),.028,'beam');segel(x+.02,h*.33,h*.62,w,'linen',.2 if w>.5 else .14);segel(x+.02,h*.65,h*.88,w*.72,'white',.12);flag(x,0,h,11,'red')
    beam((.95,0,22),(1.5,0,44),.02,'beam');tau((.12,0,100),(1.45,0,42));tau((-.62,0,80),(-1.15,0,40))
    for a in((-.2,-.14),(-.1,.1),(.35,0)):barrel(*a,17)
def gs3():
    rumpf(1.4,.29,13,'dark',bow=.7);box(-1.25,-.2,2.35,.4,12,1.5,'dwood');box(-.28,-.19,.6,.38,13,9,'white');box(-.2,-.17,.42,.34,22,8,'panel');box(.2,-.15,.03,.3,25,3,'bglass')
    for i in range(5):box(-.24+i*.11,.186,.06,.012,16,3,'lit')
    lathe(-.08,0,[(.085,30),(.078,60)],'red',18);lathe(-.08,0,[(.08,52),(.079,61)],'dark',18)
    for x in(-.85,.85):
        beam((x,0,13),(x,0,56),.018,'ochre')
        for s in(-1,1):beam((x,0,22),(x+s*.42,.05*s,44),.011,'ochre');tau((x,0,56),(x+s*.42,.05*s,44))
        for s in(-.33,.12):box(x+s,-.13,.24,.26,13.5,3.5,'rust')
    for x,y in((.55,-.1),(.6,.06),(-.62,-.08)):crate(x,y,.16,14)
def gs4():
    rumpf(1.75,.33,13,'blue',bow=.5);box(-1.6,-.29,.32,.58,12,30,'white');box(-1.5,-.31,.2,.62,36,4,'bglass');lathe(-1.52,.0,[(.07,42),(.06,54)],'red',16);beam((-1.36,0,42),(-1.36,0,60),.012,'steel');flag(-1.36,0,58,9,'white')
    for i in range(9):
        for j in range(3):
            for k in range(3+((i*7+j)%3>0)-(i>7)):box(-1.22+i*.29,-.29+j*.195,.275,.185,12+k*7.2,6.9,['teal','ochre','blue','red','panel','rust','grn2' if 'grn2' in MATS else 'teal'][(i*5+j*3+k*7+i*j)%7])
def lk1():
    rumpf(.82,.15,8,'dwood',bow=.9);beam((.74,0,2),(1.02,0,4),.03,'gold');beam((.05,0,2),(.05,0,46),.018,'beam');segel(.06,16,42,.32,'teal',.1,'linen');box(-.7,-.07,.16,.14,8,7,'red');flag(-.62,0,24,9,'gold')
    for i in range(7):
        for s in(-1,1):beam((-.48+i*.14,s*.13,8),(-.54+i*.14,s*.37,0),.008,'beam',5)
def lk2():
    rumpf(.86,.22,11,'dwood',bow=1);box(-.85,-.17,.3,.34,13,7,'wood');kanonen(-.4,4,.21,.16,8);box(-.5,-.165,.95,.33,9.6,1.8,'red')
    beam((.2,0,2),(.2,0,74),.02,'beam');segel(.22,22,46,.4,'linen',.13);segel(.22,48,66,.3,'linen',.1);beam((-.36,0,2),(-.36,0,62),.018,'beam');segel(-.34,22,54,.32,'linen',.11);beam((.66,0,16),(1.1,0,30),.015,'beam');flag(.2,0,74,11,'red')
def lk3():
    rumpf(1.0,.17,8,'dark',bow=.9);box(-.75,-.11,1.3,.22,7.5,1.6,'steel');box(.18,-.09,.24,.18,9,9,'steel');box(.40,-.08,.02,.16,13,2.6,'bglass')
    for x in(-.32,-.05):lathe(x,0,[(.045,9),(.042,28)],'steel',14);lathe(x,0,[(.044,25),(.043,29)],'dark',14)
    for y in(-.05,.05):beam((-.72,y,12),(-.40,y,12),.022,'iron',10)
    geschuetz(.62,9,.07,.24,1);beam((.1,0,10),(.1,0,40),.009,'steel');flag(-.85,0,24,8,'blue')
def lk4():
    rumpf(1.02,.2,9,'steel',bow=.8);box(-.85,-.15,1.45,.3,8.5,1.4,'panel');box(-.25,-.13,.5,.26,10,8,'white');box(-.1,-.12,.28,.24,18,6,'white');box(.16,-.11,.03,.22,19.5,3,'bglass');box(-.6,-.16,.12,.32,9,.8,'red')
    geschuetz(.52,10,.075,.24,1);lathe(-.05,0,[(.035,24),(.012,44)],'steel',12);box(-.1,-.09,.04,.18,36,3,'panel');ball(-.38,0,20,.055,'white',1,2);box(-.85,-.1,.26,.2,10,3.5,'ochre');flag(-.95,0,22,8,'blue')
def spant(x0,y0,l,w,fr,mt,haut):
    # Schiffsrumpf im Bau: Kiel, Spanten, halb beplankt
    beam((x0,y0,5),(x0+l,y0,5),.04,mt);beam((x0+l,y0,5),(x0+l+.16,y0,30),.034,mt);beam((x0,y0,5),(x0-.08,y0,27),.034,mt)
    for i in range(fr+1):
        t=i/fr;b=w*(math.sin(min(1,.18+t*1.15)*math.pi)**.6 if t<.99 else .25);x=x0+l*t
        for s in(-1,1):
            P=[(x,y0,5),(x,y0+s*b*.62,8),(x,y0+s*b*.94,16),(x,y0+s*b,28)]
            for p,q in zip(P,P[1:]):beam(p,q,.017,mt,6)
    for h,k in((9,.66),(12,.8),(15,.92)):
        for s in(-1,1):
            P=[(x0+l*t/12,y0+s*w*k*(math.sin(min(1,.18+t/12*1.15)*math.pi)**.6 if t<12 else .2),h) for t in range(13)]
            for p,q in zip(P,P[1:]):beam(p,q,.03,haut,6)
def werfta():
    box(0,0,3,3,0,1,'soil');box(.1,1.05,2.85,1.25,1,1.2,'wood')
    for i in range(9):beam((.2+i*.32,1.1,3),(.2+i*.32,2.25,3),.03,'log')
    spant(.45,1.68,1.95,.42,11,'log','log')
    for x in(.7,1.4,2.1):
        for s in(-1,1):beam((x,1.68+s*.62,1),(x,1.68+s*.36,20),.018,'beam')
    box(.2,.12,1.7,.72,1,21,'wood');gx(.2,.12,1.7,.72,22,18,'shingle','wood',.1,7);door('l',.75,.84,.55,16,'dark');win('l',1.5,.84,10,.22,7,'lit','beam')
    krahn(2.6,.55,50,'beam');logs(2.05,.2,.6,4,'x',.05);logs(.25,2.5,.95,4,'x',.055)
    for a in((1.45,2.55),(1.62,2.62)):barrel(*a,1)
    crate(1.95,2.5,.2,1);sack(2.3,2.6,1);beam((2.75,2.72,1),(2.75,2.72,40),.014,'beam');flag(2.75,2.72,40,12,'teal')
def werftn():
    box(0,0,3,3,0,1.5,'concrete');box(.15,.95,2.75,1.35,1.5,.6,'dark');box(.1,.86,2.8,.1,1,4,'concrete');box(.1,2.3,2.8,.1,1,4,'concrete')
    spant(.45,1.62,2.0,.44,12,'steel','rust');box(.62,1.36,.75,.52,18,9,'rust');box(.66,1.4,.42,.44,27,8,'steel')
    for x in(.55,2.45):
        for y in(.8,2.44):beam((x,y,3),(x,y,66),.032,'ochre')
        beam((x,.7,66),(x,2.55,66),.04,'ochre')
    for y in(1.0,2.2):beam((.4,y,69),(2.75,y,69),.034,'ochre')
    box(1.6,.98,.28,1.24,70,5,'ochre');beam((1.74,1.62,70),(1.74,1.62,42),.008,'dark');box(1.5,1.46,.48,.32,36,5,'steel')
    box(.12,.1,1.85,.58,1.5,24,'brick');gx(.12,.1,1.85,.58,25.5,12,'slate','brick',.07,6)
    for i in range(4):win('l',.3+i*.42,.68,10,.26,9,'lit','white')
    lathe(2.35,.35,[(.09,1),(.07,62)],'brick',18);lathe(2.35,.35,[(.075,56),(.072,63)],'dark',18)
    for x,y in((.25,2.55),(.5,2.62),(2.4,2.58)):crate(x,y,.22,1.5)
    for i in range(4):beam((1.0,2.52+i*.08,3),(2.0,2.52+i*.08,3),.03,'steel')
D={}
for n,f,H in(('gs1',gs1,90),('gs2',gs2,118),('gs3',gs3,90),('gs4',gs4,90),('lk1',lk1,75),('lk2',lk2,95),('lk3',lk3,72),('lk4',lk4,72)):
    for d in range(8):D[f'{n}{d}_0']=(0,H,f,(),d)
D['werfta_0']=(3,110,werfta,(),None);D['werftn_0']=(3,115,werftn,(),None)
lib.mats=models4.neu
