# Weitere Wohnhäuser und winterkahle Wälder
from lib import *
import lib,models,models2
from models import hut,fach,krug
B3=lambda a,b,r,m,r2=None,seg=6:beam((a[0],a[1],a[2]/Z),(b[0],b[1],b[2]/Z),r,m,seg,r2)
def beet(x,y,w,d,mt='leaf2'):
    ground(x,y,w,d,'soil',1.2)
    for i in range(3):
        for j in range(4):bush(x+w*(j+.5)/4,y+d*(i+.5)/3,.045,mt,60)
def stroh(b,h0,h,v,mt='thatch',o=.12):
    n=4200;rng=np.random.default_rng(5);x,y,w,d=b;u=rng.random(n);t=rng.random(n)
    if v:P=np.stack([x+w/2+(w/2+o)*t,y-.1+u*(d+.2),(h0+h*(1-t)-1.5*t*3)*Z+.015],1)
    else:P=np.stack([x-.1+u*(w+.2),y+d/2+(d/2+o)*t,(h0+h*(1-t)-1.5*t*3)*Z+.015],1)
    leaves(P,.028,mt,.12)
def h1(v):
    if v==2:
        lathe(.95,.95,[(.68,0),(.36,26),(.05,54)],'hide',12,smooth=False)
        for i in range(10):a=i*.63;beam((.95+math.cos(a)*.68,.95+math.sin(a)*.68,0),(.95-math.cos(a)*.1,.95-math.sin(a)*.1,68),.013,'beam',5)
        door('l',.82,1.57,.24,15,'dark');logs(1.5,.3,.45,3);rock(1.65,1.5,.3);sack(1.45,1.65)
    if v==3:
        b=(.3,.45,1.4,1.0);box(*b,0,9,'mud');gx(*b,9,30,'thatch2','mud',.16,6);stroh(b,9,30,0,'thatch2',.16);door('l',.85,1.45,.28,13,'dark');fence(.08,1.55,.7,.38,7);barrel(1.65,1.65);logs(1.1,1.65,.4,2,'x')
    if v==4:
        hut(.75,.8,.4,17,32,'thatch');door('l',.63,1.2,.23,13,'dark');hut(1.5,1.35,.27,12,22,'thatch2');door('l',1.42,1.62,.16,10,'dark');beet(.25,1.45,.75,.42);sack(1.55,.6)
def h2(v):
    if v==2:
        for b,f,q in(((.2,.2,1.55,.8),gx,0),((.2,1.0,.75,.8),gy,1)):
            box(*b,0,17,'wood');f(*b,17,22,'thatch','wood',.11,6);stroh(b,17,22,q,'thatch',.11)
        door('l',.45,1.8,.24,13);door('l',1.2,1.0,.24,13);win('r',1.75,.5,8,.2,7,'dark','beam');beet(1.1,1.3,.7,.5);barrel(1.05,1.15)
    if v==3:
        for x in(.4,1.0,1.6):
            for y in(.45,1.0,1.5):beam((x,y,0),(x,y,13),.035,'log')
        box(.3,.35,1.4,1.3,12,2,'wood');b=(.4,.4,1.15,.9);box(*b,14,16,'wood');gx(*b,30,25,'shingle','wood',.13,6);door('l',.8,1.3,.25,13,z=14);win('r',1.55,.7,20,.2,7,'dark','beam')
        for i in range(6):box(.85,1.65+i*.05,.26,.05,11-i*2,1.6,'wood')
        for x in(.32,.75,1.2,1.66):beam((x,1.63,14),(x,1.63,20),.012,'beam')
        beam((1.2,1.63,20),(1.66,1.63,20),.01,'beam');sack(1.3,1.45,14);crate(.15,1.6,.16)
    if v==4:
        b=(.25,.3,1.05,1.3);box(*b,0,5,'stone');box(*b,5,15,'plaster');gy(*b,20,28,'thatch2','plaster',.14,6);stroh(b,20,28,1,'thatch2',.14);door('l',.62,1.6,.26,15);win('l',.34,1.6,9,.17,7,'dark','beam');win('r',1.3,.75,9,.2,7,'dark','beam');chim(.7,.5,36,16,.16,'stone');beet(1.42,.35,.45,.95);fence(1.38,.25,.52,1.15,7);barrel(1.5,1.65)
def h3(v):
    if v==2:
        w='ochre';box(.25,.25,1.45,1.35,0,40,w);box(.22,.22,1.51,1.41,19,2,'marble');wins(.25,.25,1.45,1.35,26,5,4,.13,9,'dark','beam');win('l',.38,1.6,3,.36,13,'dark','beam',False,False);box(.33,1.6,.46,.2,16.5,1.2,'red');door('l',1.05,1.6,.24,15);wins(.25,.25,1.45,1.35,6,0,3,.15,9,'dark','beam');hip(.25,.25,1.45,1.35,40,15,'tile',.12,7,.12)
        box(1.0,1.6,.6,.2,20,1.4,'wood')
        for i in range(5):beam((1.02+i*.14,1.79,21),(1.02+i*.14,1.79,26),.009,'beam',5)
        beam((1.0,1.79,26),(1.6,1.79,26),.01,'beam',5);krug(.35,1.82,.8);krug(.5,1.85,.6)
    if v==3:
        pave(.1,.1,1.8,1.8,'slab',1.4)
        for b in((.15,.15,1.7,.5),(.15,.65,.5,.75)):box(*b,1.4,22,'white')
        gx(.15,.15,1.7,.5,23.4,11,'tile','white',.07,5);gy(.15,.65,.5,.75,23.4,10,'tile','white',.07,5);box(.65,.65,1.2,.7,1.4,.4,'grass')
        for i in range(5):col(.72+i*.27,.74,1.4,19,.032)
        for i in range(5):col(.72+i*.27,1.46,1.4,19,.032)
        box(.62,1.38,1.25,.14,20.4,2.4,'marble');slope((.6,1.62,20),(1.9,1.62,20),(1.9,1.36,25),(.6,1.36,25),'tile',3);box(1.0,.95,.45,.3,1.6,2,'marble');box(1.04,.99,.37,.22,3,1,'water');bush(1.65,1.1,.1,'leaf',200,'flower');wins(.15,.65,.5,.75,8,1,0,.13,8,'dark','beam');door('l',.3,1.4,.2,14,z=1.4);tree(.35,1.72,.42,'cyp');tree(1.75,1.75,.42,'cyp')
    if v==4:
        w='rose';box(.2,.25,1.05,1.2,0,30,w);hip(.2,.25,1.05,1.2,30,16,'tile',.11,7);wins(.2,.25,1.05,1.2,17,3,3,.13,9,'dark','beam');door('l',.55,1.45,.26,15,'teal')
        for x in(1.4,1.8):
            for y in(.4,.9,1.4):beam((x,y,0),(x,y,19),.018,'beam')
        for i in range(7):beam((1.33,.36+i*.18,19.5),(1.87,.36+i*.18,19.5),.012,'beam',5)
        rng=np.random.default_rng(3);n=900;leaves(np.stack([1.33+rng.random(n)*.55,.3+rng.random(n)*1.2,(19.5+rng.random(n)*3)*Z],1),.03,'vine',.7)
        for i in range(9):ball(1.4+R.random()*.4,.4+R.random()*1,17.5,.022,'berry',1.5,1)
        box(1.48,.7,.24,.45,0,6,'wood');krug(.3,1.68,1);bush(.9,1.7,.1,'leaf',200,'flower')
def h4(v):
    if v==2:
        w='ashlar';x,y,W,D=.3,.3,1.3,1.35;box(x,y,W,D,0,46,w);gy(x+.03,y,W-.06,D-.08,46,38,'slate',None,.03,9)
        for i in range(6):k=i*W/12;box(x+k,y+D-.1,W-2*k,.1,46+i*7,7.5,w)
        for i in range(3):win('l',x+.14+i*.4,y+D,22,.2,13,'glass','stone')
        for i in range(2):win('l',x+.3+i*.46,y+D,49,.18,11,'glass','stone')
        win('l',x+.55,y+D,70,.16,7,'dark','stone');door('l',.78,1.65,.32,16,'dwood','stone');win('l',.4,1.65,4,.24,9,'glass','stone');wins(x,y,W,D,22,0,4,.18,13,'glass','stone');wins(x,y,W,D,5,0,3,.18,9,'glass','stone');chim(1.2,.45,62,22);barrel(1.75,1.6);bush(.18,1.75,.09,'leaf',150)
    if v==3:
        for k,(x,mt,w) in enumerate(((.18,'tile','plaster'),(.98,'dtile','rose'))):
            box(x+.03,.35,.74,1.25,0,16,'stone');fach(x,.3,.8,1.36,16,30+k*7,3,4,w);h=46+k*7;gy(x,.3,.8,1.36,h,27,mt,None,.07,8);quads([[(x,1.66,h),(x+.8,1.66,h),(x+.4,1.66,h+27)]],w);beam((x+.4,1.665,h),(x+.4,1.665,h+27),.018,'dbeam',4);win('l',x+.31,1.66,h+5,.18,8,'glass','dbeam')
            for i in(0,1,2):win('l',x+.07+i*.255,1.66,31+k*8,.15,9,'glass','dbeam')
            door('l',x+.12,1.6,.24,14);win('l',x+.46,1.6,5,.2,8,'glass','beam')
        for i in(0,1,2):win('r',1.78,.42+i*.34,38,.17,9,'glass','dbeam')
        chim(.45,.55,62,20);barrel(.3,1.8);crate(1.4,1.72,.17)
    if v==4:
        w='white';box(.3,.32,1.35,1.28,0,17,'stone');fach(.25,.27,1.45,1.38,17,28,5,4,w);hip(.25,.27,1.45,1.38,45,34,'dtile',.1,9,.18);cyl(1.62,1.58,.26,14,42,'plaster',seg=24);cone(1.62,1.58,.33,56,38,'slate',28,9);lathe(1.62,1.58,[(.12,8),(.26,14)],'stone',24);beam((1.62,1.58,94),(1.62,1.58,102),.01,'gold')
        for a in(.35,1.0,1.65):
            c,s_=math.cos(a),math.sin(a);beam((1.62+c*.255,1.58+s_*.255,34),(1.62+c*.262,1.58+s_*.262,34),.07,'lit',10)
        for i in(0,2):win('l',.34+i*.29,1.65,32,.16,9,'glass','dbeam')
        for i in(0,2):win('r',1.7,.36+i*.33,32,.17,9,'glass','dbeam')
        door('l',.75,1.6,.3,14);win('l',.4,1.6,6,.2,7,'glass','beam');chim(.6,.6,66,22);bush(.2,1.78,.1,'leaf',170,'flower')
def geschosse(x,y,W,D,z,h,k,n,m,w,ww=.15,wh=12,lit=.1,rahmen='white'):
    for i in range(k):wins(x,y,W,D,z+i*h,n,m,ww,wh,'glass',rahmen,lit)
def h5(v):
    if v==2:
        x,y,W,D=.2,.2,1.6,1.55;w='white';box(x-.02,y-.02,W+.04,D+.04,0,5,'stone');box(x,y,W,D,5,42,w);geschosse(x,y,W,D,9,20,2,5,4,w);box(x-.05,y-.05,W+.1,D+.1,46,3,'ashlar');hip(x,y,W,D,49,20,'slate',.04,6,.72);box(x+.27,y+.27,W-.54,D-.54,69,1.5,'steel')
        for i in range(3):
            a=x+.17+i*.5;box(a,y+D-.24,.26,.2,49,14,w);win('l',a+.05,y+D-.04,51,.16,10,'glass','white');gy(a-.01,y+D-.25,.28,.24,63,5,'slate',w,.03,3)
        for i in range(2):a=y+.25+i*.65;box(x+W-.24,a,.2,.26,49,14,w);win('r',x+W-.04,a+.05,51,.16,10,'glass','white');gx(x+W-.25,a-.01,.24,.28,63,5,'slate',w,.03,3)
        door('l',.88,1.75,.24,16,'teal','ashlar',3);box(.8,1.75,.4,.13,0,3,'ashlar');chim(.55,.6,69,14);chim(1.3,.5,69,14)
    if v==3:
        x,y,W,D=.2,.25,1.6,1.5;w='rose';box(x-.02,y-.02,W+.04,D+.04,0,17,'ashlar');box(x,y,W,D,17,52,w);geschosse(x,y,W,D,21,17,3,5,4,w);box(x-.05,y-.05,W+.1,D+.1,69,4,'ashlar');box(x+.05,y+.05,W-.1,D-.1,73,1,'slate')
        for i in range(3):box(x-.02,y-.02,W+.04,D+.04,17.5+i*17,1.4,'ashlar')
        for z in(38,55):
            for a in(.42,1.06):
                box(a,1.75,.52,.17,z-2,1.4,'ashlar')
                for i in range(7):beam((a+.02+i*.08,1.905,z-1),(a+.02+i*.08,1.905,z+5),.006,'iron',4)
                beam((a,1.905,z+5),(a+.52,1.905,z+5),.009,'iron',4)
        door('l',.88,1.77,.26,15,'dwood','ashlar');wins(x,y,W,D,3,0,4,.18,11,'glass','ashlar');win('l',.32,1.77,3,.36,11,'glass','ashlar');win('l',1.32,1.77,3,.36,11,'glass','ashlar');lathe(1.0,1.6,[(.2,73),(.2,80),(.23,81)],'ashlar',20);dome(1.0,1.6,.2,81,'copper',1.1);chim(.4,.5,73,14,.17,w);chim(1.45,.5,73,14,.17,w)
    if v==4:
        x,y,W,D=.2,.2,1.6,1.6;w='brick';box(x,y,W,D,0,84,w);geschosse(x,y,W,D,22,16,4,5,5,w,.15,11,.15,'ashlar');box(x-.04,y-.04,W+.08,D+.08,82,4,'ashlar');box(x+.05,y+.05,W-.1,D-.1,86,.6,'slate');box(x-.02,y+D-.01,W+.04,.05,15,3,'teal')
        for i in range(3):win('l',.3+i*.5,1.8,2,.38,12,'glass','teal')
        for i in range(8):box(.24+i*.19,1.8,.19,.2,14,1,'red' if i%2 else 'linen')
        wins(x,y,W,D,4,0,4,.18,11,'glass','ashlar')
        for k in range(4):
            z=20+k*16;box(1.8,.6,.2,.75,z,.8,'iron');beam((1.99,.6,z+5),(1.99,1.35,z+5),.007,'iron',4)
            for i in range(6):beam((1.99,.6+i*.15,z),(1.99,.6+i*.15,z+5),.005,'iron',4)
            if k<3:beam((1.9,.65+(k%2)*.65,z),(1.9,1.3-(k%2)*.65,z+16),.018,'iron',4)
        for a,b in((.6,.6),(1.35,.9)):
            for u in(-.1,.1):
                for q in(-.1,.1):beam((a+u,b+q,86),(a+u,b+q,95),.01,'iron',4)
            cyl(a,b,.15,95,14,'wood',seg=20);cone(a,b,.17,109,7,'slate',20)
def h6(v):
    pave(.05,.05,1.9,1.9,'concrete');x=y=1.0
    if v==2:
        cyl(x,y,.8,1.6,11,'bglass','panel',seg=40);H=104;cyl(x,y,.66,12,H,'bglass','panel',seg=40);k=int(H/9)
        for i in range(k+1):cyl(x,y,.69,12+i*H/k,1.9,'panel',seg=40)
        for i in range(k):
            for j in range(9):
                a=-.55+j*.36
                if R.random()<.45:c,q=math.cos(a),math.sin(a);u=(-q*.09,c*.09);quads([[(x+c*.668-u[0],y+q*.668-u[1],14.5+i*H/k),(x+c*.668+u[0],y+q*.668+u[1],14.5+i*H/k),(x+c*.668+u[0],y+q*.668+u[1],20+i*H/k),(x+c*.668-u[0],y+q*.668-u[1],20+i*H/k)]],'lit')
        cyl(x,y,.4,14+H,8,'panel','solar',seg=32);beam((x,y,22+H),(x,y,46+H),.014,'steel');tree(.16,1.84,.4,'l2');tree(1.84,1.84,.4,'l2')
    if v==3:
        n=6
        for i in range(n):
            a=.18+i*.075;W=1.64-i*.13;z=1.6+i*13;box(a,.18,W-.0,W+.0,z,11,'panel');box(a+.03,.21+W-.05,W-.06,.03,z+2.5,7,'bglass');box(a+W-.02,.24,.03,W-.1,z+2.5,7,'bglass');box(a-.02,.16,W+.04,W+.04,z+11,2,'white')
            for j in range(6):
                if R.random()<.45:box(a+.08+j*(W-.2)/6,.18+W+.005,.13,.012,z+3,6,'lit')
                if R.random()<.45:box(a+W+.005,.28+j*(W-.2)/6,.012,.13,z+3,6,'lit')
            if i<n-1:
                for j in range(6):
                    for q in(0,1):
                        px,py=(a+.1+j*(W-.2)/5,.18+W-.05) if q else (a+W-.05,.28+j*(W-.2)/5);o=len(bpy.context.scene.collection.objects);bush(px,py,.055,'leaf2' if j%2 else 'leaf',90)
                        for ob in list(bpy.context.scene.collection.objects)[o:]:ob.location.z+=(z+13)*Z
        T=1.6+n*13;box(.75,.35,.45,.4,T,8,'steel')
        for i in range(2):quads([[(.68,1.0+i*.15,T+.5),(1.3,1.0+i*.15,T+.5),(1.3,.9+i*.15,T+5),(.68,.9+i*.15,T+5)]],'solar')
    if v==4:
        for(a,b,W,D,H,m) in((.2,.2,.72,1.6,128,'terra'),(1.08,.2,.72,1.6,96,'white')):
            box(a,b,W,D,1.6,H,m);k=int(H/10)
            for i in range(k):
                z=5+i*H/k;box(a+.05,b+D-.012,W-.1,.022,z,6,'bglass');box(a+W-.012,b+.06,.022,D-.12,z,6,'bglass')
                if i%2==0:box(a+.08,b+D,W-.16,.12,z-2,1.2,'panel');quads([[(a+.08,b+D+.12,z-1),(a+W-.08,b+D+.12,z-1),(a+W-.08,b+D+.12,z+3),(a+.08,b+D+.12,z+3)]],'glass')
                for j in range(3):
                    if R.random()<.45:box(a+.1+j*.19,b+D+.011,.14,.01,z+.4,5.2,'lit')
                for j in range(6):
                    if R.random()<.4:box(a+W+.011,b+.12+j*.24,.01,.17,z+.4,5.2,'lit')
            box(a-.02,b-.02,W+.04,D+.04,1.6+H,2.4,'panel');box(a+.2,b+.3,.3,.4,4+H,7,'steel')
        box(.9,.7,.2,.5,55,10,'bglass');tree(.1,1.9,.36,'l2')
def ast(p,d,L,r,n):
    q=(p[0]+d[0]*L,p[1]+d[1]*L,p[2]+d[2]*L);B3(p,q,r,ast.mt,r*.62,5 if r>.01 else 4)
    if n:
        for i in range(3 if n>1 else 4):
            v=Vector((d[0]+R.gauss(0,.52),d[1]+R.gauss(0,.52),d[2]*.85+.12+R.gauss(0,.22))).normalized();t=.55+.45*R.random();ast((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,p[2]+(q[2]-p[2])*t),v,L*(.62+.2*R.random()),r*.58,n-1)
def kahl(k):
    S=[[(.3,.3,1.1,'fir'),(.75,.42,1.2,'e'),(.32,.8,1.15,'fir')],[(.45,.32,1.25,'e'),(.2,.74,1.0,'e'),(.78,.76,1.15,'e')],[(.66,.3,1.3,'fir'),(.28,.6,1.2,'e'),(.8,.8,.9,'b')],[(.28,.35,1.1,'fir'),(.7,.6,1.45,'fir'),(.25,.85,.8,'fir')],[(.5,.5,1.5,'e')],[(.3,.3,1.1,'b'),(.72,.62,1.2,'fir'),(.25,.82,.9,'e')],[(.35,.4,1.2,'b'),(.72,.7,1.05,'b')],[(.5,.45,1.6,'fir'),(.2,.8,.9,'fir'),(.85,.78,.8,'fir')]][k]
    for x,y,s,q in S:
        if q=='fir':tree(x,y,s,'fir')
        else:
            ast.mt='white' if q=='b' else 'bark';ast((x,y,0),(0,0,1),.38*s,.036*s,0)
            for i in range(4 if q=='e' else 3):
                a=i*2.1+R.random();ast((x,y,(.24+.05*i)*s),Vector((math.cos(a)*(.55 if q=='e' else .3),math.sin(a)*(.55 if q=='e' else .3),.8)).normalized(),.27*s,.021*s,3)
            ast((x,y,.36*s),(0,0,1),.3*s,.024*s,3)
D={}
for i,(H,f) in enumerate(((75,h1),(75,h2),(75,h3),(115,h4),(125,h5),(190,h6))):
    for v in(2,3,4):D[f'h{i+1}_{v}']=(2,H,f,(v,))
for k in range(8):D[f'wkahl{k}_0']=(1,85,kahl,(k,))
AM=lib.mats
def neu():AM();mat('terra','#a8512f','#c46b42',bump=.1,scale=3)
lib.mats=neu
if __name__=='__main__':
    lib.SAMPLES=40;w=sys.argv[1].split(',') if len(sys.argv)>1 else None
    for n,(sz,H,f,a) in D.items():
        if w and not any(n.startswith(q) for q in w):continue
        R.seed(n);reset()
        try:f(*a);shoot(n,sz,H);print('OK',n,flush=True)
        except Exception:
            import traceback;print('FEHLER',n,traceback.format_exc()[-600:],flush=True)
