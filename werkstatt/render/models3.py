# Kleine Dinge am Boden und Laternen
from lib import *
import lib,models2
def halme(n,r,h,mt,x=.5,y=.5,s=.011):
    rng=np.random.default_rng(R.randrange(1<<30));a=rng.random(n)*6.283;q=rng.random(n)**.7*r;px=x+np.cos(a)*q;py=y+np.sin(a)*q;hh=h*(.5+.6*rng.random(n))*(1.1-q/r*.5);l=(q/r*.8+.2)*hh*.6;b=rng.random(n)*6.283;V=[];F=[]
    for i in range(n):
        dx,dy=math.cos(a[i])*l[i],math.sin(a[i])*l[i];w=(math.cos(b[i])*s,math.sin(b[i])*s);k=len(V);z=hh[i]/Z
        V+=[(px[i]-w[0],py[i]-w[1],0),(px[i]+w[0],py[i]+w[1],0),(px[i]+w[0]*.8+dx*.35,py[i]+w[1]*.8+dy*.35,z*.6),(px[i]-w[0]*.8+dx*.35,py[i]-w[1]*.8+dy*.35,z*.6),(px[i]+dx,py[i]+dy,z)];F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    mesh(V,F,mt)
def gras(k):
    for i in range(4+k):halme(46,.09,.15+.04*R.random(),['leaf2','leaf','birk'][i%3],.2+.6*R.random(),.2+.6*R.random())
def blumen(k):
    m=['red','yellow','flower','white'][k];c=[(.25+.5*R.random(),.25+.5*R.random()) for i in range(3)]
    for x,y in c:
        halme(40,.1,.1,'leaf2',x,y)
        for i in range(11):a=R.random()*6.28;q=R.random()**.6*.14;h=.09+.06*R.random();X,Y=x+math.cos(a)*q,y+math.sin(a)*q;beam((X,Y,0),(X,Y,h/Z),.004,'leaf',4);ball(X,Y,h/Z,.017,m,.7,1);ball(X,Y,h/Z+.5,.008,'yellow',.8,1)
def busch(k):
    for i in range(2+k%2):bush(.3+.4*R.random(),.3+.4*R.random(),.13+.07*R.random(),['leaf','leaf2','leaf'][k],520,[None,None,'berry'][k])
    halme(50,.3,.1,'leaf2')
def kiesel(k):
    for i in range(7):rock(.2+.6*R.random(),.2+.6*R.random(),.12+.25*R.random())
    halme(40,.25,.1,'leaf2')
def stumpf(k):
    cyl(.5,.5,.09,0,6,'log','cut');halme(60,.2,.1,'leaf');beam((.2,.72,1.6),(.75,.8,1.6),.04,'log',10)
def schilf(k):
    for i in range(3):
        x,y=.25+.5*R.random(),.25+.5*R.random();halme(42,.1,.36,'birk',x,y,.01)
        for j in range(5):a=R.random()*6.28;X,Y=x+math.cos(a)*.07,y+math.sin(a)*.07;h=.3+.1*R.random();beam((X,Y,0),(X+.02,Y,h/Z),.005,'leaf2',4);beam((X+.02,Y,h/Z),(X+.024,Y,(h+.06)/Z),.013,'hide',6)
def strand(k):
    beam((.2,.4,1.5),(.75,.6,1.8),.035,'log',9);beam((.5,.5,2),(.6,.35,5),.018,'log',7)
    for i in range(6):rock(.15+.7*R.random(),.15+.7*R.random(),.08+.12*R.random())
def lampe(e):
    x=y=.5
    if e==0:beam((x,y,0),(x,y,19),.018,'log',7);lathe(x,y,[(.02,17),(.045,21),(.04,21)],'iron',10);ball(x,y,24,.04,'glow',1.7,2)
    elif e==1:lathe(x,y,[(.07,0),(.05,2),(.028,4),(.028,19),(.075,22),(.07,23)],'marble',14);ball(x,y,25,.045,'glow',1.6,2)
    elif e==2:
        beam((x,y,0),(x,y,27),.02,'beam',7);beam((x,y,25),(x+.13,y,25),.012,'beam',6);beam((x,y,19),(x+.09,y,25),.009,'beam',6);box(x+.09,y-.03,.06,.06,17,6,'lit');box(x+.08,y-.04,.08,.08,23,1,'iron');box(x+.08,y-.04,.08,.08,16.3,.8,'iron')
    elif e==3:
        lathe(x,y,[(.055,0),(.05,3),(.024,5),(.018,25),(.03,26)],'iron',14);lathe(x,y,[(.028,26),(.05,32),(.05,32.4)],'lit',8,smooth=False);lathe(x,y,[(.06,32),(.03,35),(0,38)],'iron',8,smooth=False)
        for a in(-1,1):beam((x+a*.05,y,24),(x,y,24),.008,'iron',5)
    else:beam((x,y,0),(x,y,36),.018,'steel',8,.012);beam((x,y,36),(x+.2,y,37.5),.012,'steel',6);box(x+.1,y-.03,.15,.06,36.6,1.4,'steel');box(x+.12,y-.024,.12,.048,35.9,.8,'lit')
D={}
for k in range(4):D[f'dgras{k}_0']=(gras,k);D[f'dblum{k}_0']=(blumen,k)
for k in range(3):D[f'dbusch{k}_0']=(busch,k)
for k in range(2):D[f'dkies{k}_0']=(kiesel,k);D[f'dschilf{k}_0']=(schilf,k)
D['dstumpf0_0']=(stumpf,0);D['dstrand0_0']=(strand,0)
for e in range(5):D[f'lampe{e}_0']=(lampe,e)
if __name__=='__main__':
    lib.SAMPLES=36
    for n,(f,k) in D.items():
        R.seed(n);reset()
        try:f(k);shoot(n,1,48);print('OK',n,flush=True)
        except Exception:
            import traceback;print('FEHLER',n,traceback.format_exc()[-500:],flush=True)
