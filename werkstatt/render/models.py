from lib import *
def hut(x,y,r,h,rh,t,wall='mud'):
    lathe(x,y,[(r,0),(r*1.03,h*.5),(r,h)],wall,30)
    for i in range(22):a=i/22*6.283;beam((x+math.cos(a)*r*1.03,y+math.sin(a)*r*1.03,0),(x+math.cos(a)*r*1.02,y+math.sin(a)*r*1.02,h),.014,'beam',6)
    P=[];rng=np.random.default_rng(3);p=[]
    for i in range(6):a=1-i/6;p+=[(r*1.36*a+.02,h-4+rh*(1-a)),(r*1.36*a,h-4+rh*(1-a)+3)]
    lathe(x,y,p+[(0,h-4+rh)],t,36);n=5200;a=rng.random(n)*6.283;q=rng.random(n)**.5;leaves(np.stack([x+np.cos(a)*q*r*1.38,y+np.sin(a)*q*r*1.38,(h-3.5+rh*(1-q))*Z+.012],1),.03,t,.12)
    for i in range(5):beam((x,y,h+rh-12),(x+(R.random()-.5)*.2,y+(R.random()-.5)*.2,h+rh+7),.008,'beam',5)
def h1(v):
    if v:
        hut(.8,1.15,.44,19,36,'thatch2');door('l',.62,1.6,.26,14,'dark');logs(1.45,.5,.5,3);sack(1.6,1.3);barrel(1.35,1.62);beam((.25,.2,0),(.25,.2,16),.012,'beam');beam((.25,.8,0),(.25,.8,16),.012,'beam');beam((.25,.2,15),(.25,.8,15),.008,'beam')
    else:
        hut(1.05,.95,.5,19,40,'thatch');door('l',.9,1.45,.28,14,'dark');logs(.25,1.35,.45,3);sack(1.6,1.6);sack(1.72,1.5);rock(.3,.4,.35)
def h2(v):
    f=gy if v else gx;b=(.42,.35,1.05,1.3) if v else (.32,.45,1.35,1.05)
    box(*b,0,4,'stone');box(*b,4,17,'wood')
    for c in((0,0),(1,0),(0,1),(1,1)):box(b[0]+c[0]*b[2]-.03,b[1]+c[1]*b[3]-.03,.06,.06,0,22,'beam')
    f(*b,21,30,'thatch' if not v else 'thatch2','wood',.13,6);n=4200;rng=np.random.default_rng(5)
    x,y,w,d=b;u=rng.random(n);t=rng.random(n);
    if v:P=np.stack([x+w/2+(w/2+.13)*t,y-.1+u*(d+.2),(21+30*(1-t)-1.5*t*3)*Z+.015],1)
    else:P=np.stack([x-.1+u*(w+.2),y+d/2+(d/2+.13)*t,(21+30*(1-t)-1.5*t*3)*Z+.015],1)
    leaves(P,.028,'thatch',.12);door('l',x+w*.4,y+d,.27,15);win('r',x+w,y+d*.4,9,.2,8,'dark','beam');fence(.1,.1,1.8,1.8,8);crate(.2,1.6,.14);barrel(1.7,1.6);sack(1.55,1.72)
def h3(v):
    w='white' if v else 'rose';box(.2,.18,1.6,.72,0,34,w);gx(.2,.18,1.6,.72,34,14,'tile',w);wins(.2,.18,1.6,.72,20,4,2,.13,9,'dark','beam');box(.2,.9,.66,.9,0,20,w);gy(.2,.9,.66,.9,20,12,'tile',w);wins(.2,.9,.66,.9,8,2,2,.12,8,'dark','beam')
    pave(.86,.9,.95,.9);box(1.0,1.05,.42,.42,1.5,2,'marble');box(1.04,1.09,.34,.34,2.5,1.3,'water');col(1.72,1.0,1,17,.035);col(1.72,1.72,1,17,.035);box(1.66,.95,.12,.84,18,2,'beam');door('l',1.35,.9,.2,15)
    for a in((.98,1.66),(1.5,1.66)):lathe(*a,[(.03,0),(.055,3),(.045,7),(.05,8)],'pot',14,1.5);bush(a[0],a[1],.09,'leaf2',160)
    tree(1.55,1.33,.42,'cyp') if v else bush(1.58,1.3,.13,'leaf',300,'flower')
def fach(x,y,w,d,z,h,n,m,wall='white'):
    box(x,y,w,d,z,h,wall);b=.045;zb=b/Z
    for k in(0,.5,1):box(x-.012,y-.012,w+.024,d+.024,z+(h-zb)*k,zb,'dbeam')
    for i in range(n+1):box(x+(w-b)*i/n,y+d-.03,b,.045,z,h,'dbeam')
    for i in range(m+1):box(x+w-.03,y+(d-b)*i/m,.045,b,z,h,'dbeam')
    for i in(0,n-1):beam((x+w*i/n+.03,y+d+.004,z+(h/2 if i else 1)),(x+w*(i+1)/n,y+d+.004,z+(1 if i else h/2)),.016,'dbeam',4)
    beam((x+w+.004,y+.03,z+1),(x+w+.004,y+d/m,z+h/2),.016,'dbeam',4)
def h4(v):
    r='dtile' if v else 'tile';w='white' if v else 'plaster';box(.28,.3,1.45,1.35,0,17,'stone');door('l',.8,1.65,.32,14);win('r',1.73,.8,6,.22,7,'glass','beam');win('l',1.3,1.65,6,.2,7,'glass','beam')
    fach(.22,.24,1.57,1.47,17,27,5,4,w)
    for i in(0,2,4):win('l',.31+i*.314,1.71,32,.16,8.5,'lit' if i==2 else 'glass','dbeam')
    for i in(0,2):win('r',1.79,.36+i*.367,32,.18,8.5,'glass','dbeam')
    if v:
        gx(.22,.24,1.57,1.47,44,40,r,None,.13,9);fz=44;quads([[(1.79,1.71,44),(1.79,.24,44),(1.79,.975,84)]],w)
        for t in(.25,.5,.75):beam((1.795,1.71-1.47*t,44),(1.795,1.71-1.47*t,44+40*(1-abs(2*t-1))),.02,'dbeam',4)
        win('r',1.79,.88,54,.19,9,'glass','dbeam');chim(.6,.45,62,24)
    else:
        gy(.22,.24,1.57,1.47,44,40,r,None,.13,9);quads([[(.22,1.71,44),(1.79,1.71,44),(1.005,1.71,84)]],w)
        for t in(.25,.5,.75):beam((.22+1.57*t,1.715,44),(.22+1.57*t,1.715,44+40*(1-abs(2*t-1))),.02,'dbeam',4)
        win('l',.91,1.71,54,.19,9,'glass','dbeam');chim(1.35,.5,58,26)
    barrel(.35,1.8);barrel(.5,1.84);crate(1.5,1.76,.14)
def h5(v):
    w='brick' if v else 'ybrick';x,y,W,D=.2,.2,1.6,1.6;box(x-.03,y-.03,W+.06,D+.06,0,4,'stone');box(x,y,W,D,4,64,w)
    for z in(24,46):box(x-.025,y-.025,W+.05,D+.05,z,1.8,'ashlar')
    for z in(28,50):wins(x,y,W,D,z,5,5,.15,12.5,'glass','white',.12)
    box(x-.05,y-.05,W+.1,D+.1,66,3.4,'ashlar');box(x+.06,y+.06,W-.12,D-.12,69,.8,'slate')
    for a in(0,1):box(x-.03,y+(D-.03)*a,W+.06,.06,69,4,w);box(x+(W-.03)*a,y-.03,.06,D+.06,69,4,w)
    for i in range(2):
        win('l',.3+i*.95,1.8,5,.48,14,'glass','teal' if v else 'dwood',True,True);box(.27+i*.95,1.8,.54,.17,20.5,1.2,'red' if v else 'teal')
    door('l',.9,1.8,.22,16,'dwood','ashlar',4);wins(x,y,W,D,7,0,4,.18,12,'glass','white')
    for a,b in((.4,.45),(1.35,.4)):chim(a,b,69,18,.17,w)
    if v:hip(x,y,W,D,69,15,'slate',.02,5,.45)
    else:box(.8,.8,.45,.4,69,9,'slate');cyl(1.4,1.25,.15,70,10,'wood');cone(1.4,1.25,.17,80,6,'slate')
    beam((1.86,1.86,0),(1.86,1.86,22),.012,'iron');ball(1.86,1.86,23,.035,'lit',1.2,2)
def h6(v):
    pave(.05,.05,1.9,1.9,'concrete');H=124 if v else 98;box(.16,.16,1.68,1.68,1.6,12,'bglass');box(.12,.12,1.76,1.76,13,2,'panel');x,y,W=.3,.3,1.4;box(x,y,W,W,15,H,'bglass')
    fl=int(H/9.2)
    for i in range(fl+1):box(x-.02,y-.02,W+.04,W+.04,15+i*H/fl,2.1,'panel')
    for i in range(8):
        a=(W-.02)*i/7
        box(x+a,y+W-.01,.02,.035,15,H,'panel' if v else 'steel');box(x+W-.01,y+a,.035,.02,15,H,'panel' if v else 'steel')
    for i in range(16):
        f=R.randrange(fl);k=R.randrange(7);s=W/7
        if R.random()<.6:box(x+k*s+.025,y+W-.012,s-.03,.02,17.5+f*H/fl,6.3,'lit')
        else:box(x+W-.012,y+k*s+.025,.02,s-.03,17.5+f*H/fl,6.3,'lit')
    if v:
        for k in range(4):
            z=15+H*(k+1)/5
            for a in(.4,1.0):bush(a+.2,1.76,.07,'leaf2',120);bpy.context.scene.collection.objects[-1].location.z+=z*Z;bpy.context.scene.collection.objects[-2].location.z+=z*Z
    T=15+H+2;box(.4,.4,.5,.5,T,9,'steel');box(1.05,.45,.5,.5,T,.8,'grass')
    for i in range(3):quads([[(.42,1.2+i*.17,T+1),(1.55,1.2+i*.17,T+1),(1.55,1.07+i*.17,T+6),(.42,1.07+i*.17,T+6)]],'solar')
    beam((.6,.6,T+9),(.6,.6,T+26),.01,'steel');tree(.14,1.86,.4,'l2');tree(1.86,1.86,.36,'l2')
def z0():
    hut(1.05,1.05,.75,27,54,'thatch');door('l',.85,1.82,.38,18,'dark');x,y=2.15,1.75
    for i in range(10):a=i*.628;rock(x+math.cos(a)*.2,y+math.sin(a)*.2,.2)
    for i in range(5):a=i*1.25;beam((x+math.cos(a)*.12,y+math.sin(a)*.12,0),(x,y,9),.022,'log')
    for i in range(4):ball(x+(i%2)*.03,y+(i//2)*.03,6+i*3,.05-.009*i,'glow',1.7,2)
    for i in range(7):a=i*.9-1.2;rock(1.75+math.cos(a)*.95,1.35+math.sin(a)*1.1,.55+.2*R.random(),sz=1.5) if math.cos(a)>.1 else None
    logs(.35,2.2,.55,4);flag(.35,.35,0,48,'red');sack(1.2,2.4);sack(1.33,2.5);barrel(1.6,2.55)
def tempelbau(x,y,w,d,z,h,n,m,roof,rh=26):
    stairs(x-.18,y-.18,w+.36,d+.36,0,z,3);box(x+.26,y+.26,w-.52,d-.52,z,h,'ochre');door('l',x+w/2-.16,y+d-.26,.32,h*.7,'dwood','marble',z)
    for i in range(n):col(x+.07+(w-.14)*i/(n-1),y+d-.07,z,h);col(x+.07+(w-.14)*i/(n-1),y+.07,z,h)
    for i in range(1,m-1):col(x+w-.07,y+.07+(d-.14)*i/(m-1),z,h);col(x+.07,y+.07+(d-.14)*i/(m-1),z,h)
    box(x-.03,y-.03,w+.06,d+.06,z+h,4,'marble');box(x-.05,y-.05,w+.1,d+.1,z+h+4,2.4,'marble');gx(x-.02,y-.02,w+.04,d+.04,z+h+6.4,rh,roof,'marble',.06,8)
def z1():
    pave(0,0,3,3);tempelbau(.42,.4,2.15,1.9,9,36,7,6,'tile',30);flag(1.5,2.72,0,46,'teal')
    for x in(.3,2.7):lathe(x,2.7,[(.1,0),(.05,3),(.05,9),(.12,14),(.1,15)],'marble',16);ball(x,2.7,16,.07,'glow',1.5,2)
def uhr(side,x,y,z,r):
    c='l'==side;beam((x,y,z),(x if not c else x,y+.03 if c else y,z) if c else (x+.03,y,z),r,'white',24);d=.036
    for a,l in((1.6,.75),(-.3,.5)):
        q=(math.cos(a)*r*l,math.sin(a)*r*l/Z);beam((x,y+d,z),(x+q[0],y+d,z+q[1]),.012,'dark',4) if c else beam((x+d,y,z),(x+d,y+q[0],z+q[1]),.012,'dark',4)
def z2():
    pave(0,0,3,3,'stone',1);box(.35,.45,2.3,1.6,0,50,'ashlar');wins(.35,.45,2.3,1.6,27,6,4,.17,15,'bglass','ashlar',.1);wins(.35,.45,2.3,1.6,6,6,4,.17,11,'glass','ashlar');gx(.35,.45,2.3,1.6,50,42,'dtile','ashlar',.1,9)
    box(1.05,1.75,.85,.85,0,84,'ashlar');door('l',1.27,2.6,.4,22,'dwood','stone');win('l',1.36,2.6,34,.22,16,'bglass','stone');win('r',1.9,2.06,34,.22,16,'bglass','stone');uhr('l',1.475,2.6,68,.17);uhr('r',1.9,2.175,68,.17);box(1.0,1.7,.95,.95,82,3.4,'stone');hip(1.05,1.75,.85,.85,85.4,46,'copper',.06,8);flag(1.475,2.175,130,20,'red')
    for x in(.5,2.5):tree(x,2.65,.42,'l2')
def z3():
    pave(0,0,3,3,'slab',1);box(.17,.37,2.66,2.06,0,5,'stone');box(.2,.4,2.6,2,5,60,'rose')
    for z in(10,38):wins(.2,.4,2.6,2,z,8,6,.17,18,'glass','white',.12)
    for i in range(9):box(.2+2.56*i/8,2.38,.05,.05,5,60,'ashlar')
    box(.14,.34,2.72,2.12,33,2.4,'ashlar');box(.12,.32,2.76,2.16,64,4,'ashlar');hip(.2,.4,2.6,2,68,30,'slate',.04,8,.3)
    box(1.02,1.7,.96,.9,0,98,'ashlar');door('l',1.27,2.6,.46,26,'dwood','marble');win('l',1.34,2.6,40,.32,22,'glass','white');uhr('l',1.5,2.6,82,.2);uhr('r',1.98,2.15,82,.2);box(.97,1.65,1.06,1,98,4,'ashlar');lathe(1.5,2.15,[(.42,102),(.42,112),(.45,113)],'ashlar',30);dome(1.5,2.15,.44,113,'copper',1.05);lathe(1.5,2.15,[(.08,130),(.08,139),(0,146)],'gold',16);flag(1.5,2.15,144,20,'red')
    for x in(.35,2.65):bush(x,2.7,.15,'leaf',300);beam((x+.18,2.8,0),(x+.18,2.8,24),.012,'iron');ball(x+.18,2.8,25,.035,'lit',1.2,2)
def z4():
    pave(0,0,3,3,'concrete');cyl(1.5,1.5,1.12,1,8,'panel');p=1.5
    for i in range(6):r=1.05-.035*i*i*.4;cyl(p,p,r,9+i*9.4,8,'bglass',seg=48);cyl(p,p,r+.04,17+i*9.4,1.7,'panel',seg=48)
    for i in range(30):a=i/30*6.283;beam((p+math.cos(a)*1.06,p+math.sin(a)*1.06,9),(p+math.cos(a)*.72,p+math.sin(a)*.72,64),.011,'panel',5)
    cyl(p,p,.5,66,44,'bglass',seg=40)
    for i in range(5):cyl(p,p,.53,66+i*10.5,1.8,'panel',seg=40)
    dome(p,p,.5,110,'bglass',.7);beam((p,p,124),(p,p,158),.018,'steel',r2=.004)
    for a in((.25,2.75),(2.75,2.75),(2.75,.25)):tree(*a,.5,'l2')
def holz():
    box(.2,.2,1,.85,0,18,'wood');gx(.2,.2,1,.85,18,22,'shingle','wood');door('l',.5,1.05,.28,14);logs(1.4,.25,1.05,5);logs(.2,1.55,.7,3,'x');cyl(1.25,1.62,.09,0,8,'log','cut');beam((1.25,1.62,8),(1.38,1.7,19),.012,'beam');box(1.2,1.58,.09,.03,8,4,'steel')
    for i in range(14):q=R.random()*.4;ball(1.2+q,1.5+R.random()*.3,.5,.014,'cut',.5,1)
def sammler():
    hut(.7,.7,.42,12,32,'thatch2');door('l',.58,1.1,.22,12,'dark')
    for a in((1.62,.35),(1.68,.9),(1.62,1.45),(1.08,1.65),(.4,1.65)):bush(*a,.2,'leaf',520,'berry')
    lathe(1.2,1.15,[(.05,0),(.09,5),(.08,5)],'thatch',16);ball(1.2,1.15,4.4,.07,'berry',.6,2,.2)
def jaeger():
    lathe(.8,.8,[(.62,0),(.33,24),(.05,48)],'hide',14,smooth=False)
    for i in range(9):a=i*.7;beam((.8+math.cos(a)*.62,.8+math.sin(a)*.62,0),(.8-math.cos(a)*.1,.8-math.sin(a)*.1,62),.013,'beam',5)
    door('l',.66,1.36,.24,15,'dark')
    for y in(.35,1.05):
        beam((1.55,y,0),(1.55,y,21),.015,'beam');beam((1.55,y+.55,0),(1.55,y+.55,21),.015,'beam');beam((1.55,y,20),(1.55,y+.55,20),.012,'beam');mesh([(1.56,y+.05,19),(1.56,y+.5,19),(1.56,y+.52,9),(1.56,y+.4,4),(1.56,y+.27,8),(1.56,y+.14,4),(1.56,y+.02,9)],[tuple(range(7))],'hide')
    rock(.4,1.6,.4);logs(.75,1.6,.3,2)
def fischer():
    box(.28,.28,1,.9,0,17,'wood');gy(.28,.28,1,.9,17,21,'shingle','wood');door('l',.6,1.18,.26,13)
    for i in(0,1):beam((1.6,.3+i*1.1,0),(1.6,.3+i*1.1,23),.015,'beam')
    beam((1.6,.3,21),(1.6,1.4,21),.011,'beam')
    for i in range(9):ball(1.6,.42+i*.107,16,.018,'steel',3,2)
    V=[];F=[];n=9
    for i in range(n+1):t=i/n*2-1;w=.14*(1-t*t)**.6;V+=[(.8+t*.45,1.62-w,7),(.8+t*.4,1.62,0),(.8+t*.45,1.62+w,7)]
    for i in range(n):a=3*i;F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    mesh(V,F,'wood');box(.7,1.5,.06,.24,4.5,1,'beam');box(.95,1.5,.06,.24,4.5,1,'beam');barrel(1.45,1.75);crate(.12,1.3,.14)
def stein():
    for a in((.45,.5,1.5),(1.0,.35,1.1),(.35,1.05,.9)):rock(*a)
    for i in range(3):
        for j in range(3-i):box(1.05+j*.27+i*.13,1.35,.25,.22,i*7.5,7.2,'ashlar')
    box(1.2,.85,.3,.24,0,8,'ashlar')
    for i in range(16):rock(.3+R.random()*1.4,.7+R.random()*1.1,.1+.1*R.random())
    for a,b in(((1.5,.5,0),(1.7,.75,40)),((1.9,.55,0),(1.7,.75,40)),((1.72,1.1,0),(1.7,.75,40))):beam(a,b,.018,'beam')
    beam((1.7,.75,40),(1.7,.75,16),.006,'linen');box(1.62,.67,.16,.16,9,7,'ashlar')
def feuer():
    for i in range(11):a=i*.571;rock(.5+math.cos(a)*.27,.5+math.sin(a)*.27,.24)
    for i in range(6):a=i*1.05;beam((.5+math.cos(a)*.19,.5+math.sin(a)*.19,0),(.5,.5,11),.026,'log')
    for i in range(5):ball(.5+.02*math.sin(i*3),.5,6+i*3.6,.075-.013*i,'glow',1.7,2,.2,i)
    logs(.05,.75,.2,1)
def lager():
    box(.2,.2,1.6,1.3,0,3,'stone');box(.2,.2,1.6,1.3,3,23,'wood')
    for i in range(6):box(.18+i*.312,1.48,.05,.04,0,26,'beam')
    for i in range(5):box(1.78,.18+i*.32,.04,.05,0,26,'beam')
    gx(.2,.2,1.6,1.3,26,25,'shingle','wood');door('l',.72,1.5,.56,20,'dark');box(.55,1.51,.2,.03,1,20,'dwood');win('r',1.8,.75,32,.2,9,'dark','beam');beam((1.75,.85,46),(2.0,.85,46),.02,'beam')
    crate(.14,1.62,.2);crate(.38,1.66,.17);crate(.2,1.65,.15,6.8);barrel(1.5,1.72);barrel(1.68,1.7);sack(1.34,1.72);sack(1.35,1.62)
def farm():
    ground(1.12,.06,1.8,2.88,'soil');crop(1.18,.12,1.68,2.76,'wheat',.2,15000,15);ground(.06,1.5,1.0,1.44,'soil');crop(.12,1.55,.9,1.34,'wheat',.13,4200,8)
    box(.2,.2,.75,.95,0,18,'plaster');gy(.2,.2,.75,.95,18,17,'tile','plaster');door('l',.42,1.15,.24,13);win('r',.95,.5,7,.16,7,'dark','beam');sack(.75,1.27);barrel(.28,1.3);cone(.88,1.35,.13,0,20,'thatch')
def baecker():
    box(.2,.2,1.3,1.15,0,24,'white');gx(.2,.2,1.3,1.15,24,21,'tile','white');door('l',.35,1.35,.25,16);win('l',.88,1.35,7,.38,11,'lit','beam');box(.83,1.36,.5,.17,20,1.2,'red');win('r',1.5,.65,9,.2,9,'glass','beam');chim(1.05,.4,34,22,.18);lathe(1.68,1.5,[(.25,0),(.25,7)],'stone',24);dome(1.68,1.5,.25,7,'pot',.75);win('l',1.6,1.74,3,.15,6,'glow','stone',False,False)
    box(.85,1.62,.5,.16,0,8,'wood')
    for i in range(4):ball(.92+i*.12,1.7,9.3,.045,'thatch',.6,2)
    sack(.3,1.65);sack(.43,1.7)
def lehm():
    for i in range(5):lathe(.95,.95,[(.86-.15*i,2-i*.0),(.82-.15*i,1.4)],'clay',34)
    lathe(.95,.95,[(.92,0),(.86,5),(.72,3),(.66,1.6),(.45,1.2),(0,1)],'clay',34);lathe(.95,.95,[(.42,1.7),(0,1.71)],'water',30)
    for a in((1.62,.4,.2),(1.7,1.4,.24),(.5,1.75,.2)):ball(a[0],a[1],0,a[2],'clay',.75,3,.3,a[0])
    beam((1.4,1.5,0),(1.52,1.45,24),.012,'beam');crate(1.15,1.68,.18);ball(1.24,1.77,6,.08,'clay',.6,2,.2);box(.9,.05,.12,.7,4,1,'wood')
def ziegel():
    lathe(.8,.8,[(.55,0),(.52,12),(.4,26),(.24,38),(.22,41)],'brick',34);lathe(.8,.8,[(.2,41),(.17,34)],'dark',24);door('l',.66,1.29,.28,12,'glow','stone');lathe(.8,.8,[(.555,8),(.555,10)],'iron',34)
    for a,b,h in((1.4,.2,10),(1.4,.6,15),(1.42,1.0,8),(1.42,1.4,13),(.2,1.55,9),(.6,1.6,6)):box(a,b,.36,.28,0,h,'brick')
    for i in range(12):box(1.0+R.random()*.35,1.5+R.random()*.3,.07,.035,0,1.4,'brick')
    logs(.15,.05,.3,3,'x',.035)
def krug(x,y,s,z=0,mt='pot'):lathe(x,y,[(.035*s,0),(.085*s,4*s),(.095*s,7*s),(.05*s,11*s),(.04*s,12*s),(.06*s,13.5*s),(.045*s,13.4*s)],mt,20,z)
def toepfer():
    box(.2,.2,1.15,1.05,0,22,'ochre');gy(.2,.2,1.15,1.05,22,19,'tile','ochre');door('l',.6,1.25,.32,16);win('r',1.35,.6,9,.18,8,'dark','beam')
    for a in((1.62,.3,1),(1.68,.62,.8),(1.55,.9,1.15),(1.72,1.15,.9),(1.4,1.5,1.1),(1.65,1.6,.85),(1.1,1.62,1),(.85,1.68,.75),(.35,1.6,1.2)):krug(*a)
    box(1.5,.2,.3,.06,0,16,'wood')
def brunnen():
    pave(.06,.06,.88,.88,'slab',1.2);lathe(.5,.5,[(.34,1),(.34,9),(.37,9.5),(.37,11),(.3,11),(.3,8)],'marble',30);lathe(.5,.5,[(.3,8.6),(0,8.61)],'water',30);lathe(.5,.5,[(.07,1),(.05,16),(.16,20),(.17,22),(.05,21),(.04,28),(0,30)],'marble',22)
    for i in range(6):
        a=i*1.047;p=[(.5+math.cos(a)*q,.5+math.sin(a)*q,21-((q-.14)*62)**1.7*.32) for q in(.14,.18,.22,.25)]
        for j in range(3):beam(p[j],p[j+1],.007,'panel',5)
def tempel():
    pave(0,0,3,3);tempelbau(.5,.55,1.95,1.75,13,38,6,5,'copper',28)
    for x in(.3,2.6):lathe(x,2.75,[(.1,0),(.05,3),(.05,11),(.13,16),(.11,17)],'marble',16);ball(x,2.75,18,.075,'glow',1.5,2)
    for y in(.4,2.0):tree(2.82,y,.45,'cyp')
def biblio():
    pave(0,0,2,2);stairs(.14,.14,1.72,1.72,1,8,3);box(.5,.5,1,1,9,36,'ochre');door('l',.86,1.5,.28,24,'dwood','marble',9)
    for i in range(5):col(.36+i*.32,1.64,9,36,.045);col(1.64,.36+i*.32,9,36,.045) if i<4 else 0
    box(.26,.26,1.48,1.48,45,4,'marble');box(.23,.23,1.54,1.54,49,2,'marble');lathe(1,1,[(.56,51),(.56,58),(.59,59)],'marble',36);dome(1,1,.56,59,'copper',.85);lathe(1,1,[(.05,76),(.05,80),(0,88)],'gold',14)
def kontor():
    box(.2,.2,1.5,1.2,0,17,'stone');box(.17,.17,1.56,1.26,17,17,'plaster');wins(.17,.17,1.56,1.26,20,5,4,.15,9,'glass','beam',.2);hip(.17,.17,1.56,1.26,34,24,'tile',.12,7,.25);door('l',.78,1.4,.34,14);wins(.2,.2,1.5,1.2,6,0,3,.18,7,'glass','beam');flag(.95,.8,56,26,'yellow')
    for a in((.2,1.6,.2),(.42,1.63,.16),(1.35,1.6,.22)):crate(*a)
    crate(.28,1.64,.14,7);barrel(1.7,1.7);barrel(1.74,1.52);sack(1.2,1.72);sack(.7,1.75);beam((1.3,1.44,14),(1.3,1.9,14),.012,'beam')
def schaf():
    fence(.12,.12,2.76,2.76,9);box(.3,.3,.9,.75,0,13,'wood');gx(.3,.3,.9,.75,13,16,'thatch','wood',.1,5);door('l',.6,1.05,.3,11,'dark')
    for i,(a,b) in enumerate(((1.7,.6),(2.3,.9),(1.9,1.5),(.8,1.8),(1.4,2.1),(2.4,2.2),(.6,2.5),(1.8,2.6),(2.55,1.5))):sheep(a,b,i*1.7)
    box(1.5,.35,.5,.14,0,5,'wood');cone(2.65,.4,.17,0,20,'thatch')
def weber():
    box(.2,.2,1.4,1.2,0,16,'stone');fach(.17,.17,1.46,1.26,16,17,4,3);gy(.17,.17,1.46,1.26,33,27,'dtile','white',.1);door('l',.72,1.4,.3,14);win('l',.24,1.4,6,.26,7,'glass','beam');win('r',1.6,.7,6,.26,7,'glass','beam');win('l',.8,1.43,42,.18,8,'glass','dbeam')
    for i in(1,3):win('r',1.63,.12+i*.31,21,.16,8,'glass','dbeam')
    for i,q in enumerate(('red','teal','yellow')):
        x=.2+i*.52
        for a in(0,.42):beam((x+a,1.82,0),(x+a,1.82,21),.012,'beam',5)
        beam((x,1.82,20),(x+.42,1.82,20),.01,'beam',5);mesh([(x+.03+.36*k/6,1.82+.015*math.sin(k*2),z) for z in(19.5,6) for k in range(7)],[(k,k+1,k+8,k+7) for k in range(6)],q,None,True)
def brauer():
    box(.2,.2,1.4,1.2,0,29,'wood');box(.17,.17,1.46,1.26,0,8,'stone')
    for i in range(5):box(.18+i*.345,1.39,.045,.04,0,29,'dbeam')
    gx(.2,.2,1.4,1.2,29,27,'dtile','wood');door('l',.72,1.42,.36,16);wins(.2,.2,1.4,1.2,16,2,2,.2,8,'lit','beam');chim(1.1,.4,46,24,.2);lathe(.5,.55,[(.17,44),(.17,54),(0,64)],'copper',20)
    for a,b,z in((.3,1.72,0),(.5,1.74,0),(.4,1.73,10),(1.5,1.72,0),(1.7,1.7,0),(1.75,.5,0),(1.76,.72,0),(1.76,.61,10)):barrel(a,b,z,1.05)
def mine(m='ore',r='rock'):
    for a in((.55,.5,2.2),(1.1,.45,1.9),(.45,1.05,1.7),(1.35,.85,1.1)):rock(*a,sz=1)
    rock(.9,.8,2,m);box(.83,1.1,.44,.35,0,21,'dark')
    for x in(.8,1.24):box(x,1.42,.06,.06,0,22,'beam')
    box(.76,1.41,.58,.08,21,3.4,'beam')
    for x in(.95,1.13):beam((x,1.45,1),(x,2,1),.009,'steel',5)
    for i in range(5):box(.88,1.5+i*.1,.32,.035,0,1,'beam')
    box(.93,1.62,.22,.24,3,6.5,'iron');
    for i in range(5):rock(.98+.12*R.random(),1.68+.13*R.random(),.17,m);bpy.context.scene.collection.objects[-1].location.z+=.2
    for i in range(12):rock(1.4+R.random()*.45,1.35+R.random()*.45,.13+.12*R.random(),m)
    beam((.7,1.55,0),(.7,1.55,16),.01,'beam');ball(.7,1.55,16,.03,'lit',1.3,2)
def erz():mine('ore')
def kupfer():mine('cu')
def schmied():
    box(.2,.2,1.25,1.15,0,24,'dstone');gx(.2,.2,1.25,1.15,24,23,'slate','dstone');door('l',.32,1.35,.55,17,'dark','beam');box(.4,1.3,.34,.06,2,9,'glow');chim(1.05,.35,28,30,.26,'dstone');win('r',1.45,.6,9,.2,8,'lit','beam')
    cyl(1.2,1.65,.08,0,7,'log','cut');box(1.08,1.6,.24,.09,7,3.5,'iron');beam((1.32,1.645,9),(1.4,1.645,10),.03,'iron',r2=.005);box(1.55,.4,.2,.7,0,2,'coal')
    for i in range(16):rock(1.57+R.random()*.17,.42+R.random()*.65,.14,'coal')
    barrel(.35,1.7);beam((1.6,1.35,0),(1.48,1.3,18),.01,'beam')
def schule():
    box(.17,.17,1.56,1.36,0,5,'stone');box(.2,.2,1.5,1.3,5,31,'rose');wins(.2,.2,1.5,1.3,12,4,4,.17,15,'glass','white',.1);gx(.2,.2,1.5,1.3,36,24,'dtile','rose',.1,8);box(.78,.68,.34,.34,48,20,'white');win('l',.87,1.02,55,.16,9,'dark','beam');hip(.78,.68,.34,.34,68,17,'slate',.05,5);door('l',.82,1.5,.28,16,'dwood','ashlar',2);box(.74,1.5,.44,.14,0,2,'ashlar');tree(1.76,1.76,.5,'l2');fence(.1,1.7,.6,.22,6,'beam',.12)
def wache():
    box(.2,.2,.6,.6,0,5,'dstone');box(.22,.22,.56,.56,5,48,'stone')
    for i in range(3):
        for s in(0,1):box(.2+i*.22,.76*s+.12*(1-s),.1,.1,49,4,'stone');box(.76*s+.12*(1-s),.2+i*.22,.1,.1,49,4,'stone')
    box(.12,.12,.76,.76,53,7,'stone');box(.18,.18,.64,.64,60,.6,'wood')
    for i in range(4):
        for a,b in((.12+i*.213,.78),(.78,.12+i*.213),(.12+i*.213,.12),(.12,.12+i*.213)):box(a,b,.12,.1,60,5,'stone')
    door('l',.38,.78,.24,15);win('l',.46,.78,30,.08,11,'dark','stone');win('r',.78,.46,30,.08,11,'dark','stone');flag(.5,.5,60,27,'red');lathe(.72,.72,[(.05,60),(.08,66)],'iron',12);ball(.72,.72,68,.05,'glow',1.4,2)
def spitz(side,x,y,z,w,h,mt='bglass'):
    win(side,x,y,z,w,h,mt,'ashlar',False,True);m=w/2;f=.02
    if side=='l':mesh([(x-.01,y+f,z+h),(x+w+.01,y+f,z+h),(x+m,y+f,z+h+w*30)],[(0,1,2)],mt)
    else:mesh([(x+f,y-.01,z+h),(x+f,y+w+.01,z+h),(x+f,y+m,z+h+w*30)],[(0,1,2)],mt)
def dom():
    pave(0,0,4,4,'slab',1);box(.4,.75,3,2.5,0,30,'ashlar');slope((.35,3.32,28),(3.4,3.32,28),(3.4,2.75,44),(.35,2.75,44),'slate',4);box(.45,1.2,3.05,1.6,0,62,'ashlar');gx(.45,1.2,3.05,1.6,62,50,'slate','ashlar',.07,12)
    for i in range(7):
        x=.62+i*.36;spitz('l',x,3.25,8,.17,13);spitz('l',x,2.8,46,.15,9);box(x-.13,3.22,.09,.2,0,34,'ashlar');hip(x-.13,3.22,.09,.2,34,9,'ashlar',.01,2);beam((x-.085,3.32,36),(x-.085,2.8,54),.025,'ashlar',4)
    for y in(.78,2.5):
        box(2.95,y,.74,.74,0,112,'ashlar')
        for z in(34,68,100):box(2.92,y-.03,.8,.8,z,3,'ashlar')
        for z in(10,42,76):spitz('l',3.2,y+.74,z,.24,17,'dark' if z==76 else 'bglass');spitz('r',3.69,y+.25,z,.24,17,'dark' if z==76 else 'bglass')
        for a in(0,1):
            for b in(0,1):box(2.93+.68*a,y-.02+.68*b,.1,.1,112,8,'ashlar');hip(2.93+.68*a,y-.02+.68*b,.1,.1,120,15,'slate',.01,3)
        hip(3.0,y+.05,.64,.64,113,72,'slate',.02,12);lathe(3.32,y+.37,[(.03,184),(0,198)],'gold',10)
    box(3.45,1.5,.2,1.02,0,72,'ashlar');beam((3.64,2.01,54),(3.68,2.01,54),.27,'ashlar',28);beam((3.66,2.01,54),(3.7,2.01,54),.22,'bglass',28)
    for i in range(6):a=i*1.047;beam((3.705,2.01,54),(3.705,2.01+math.cos(a)*.22,54+math.sin(a)*.22/Z),.012,'ashlar',4)
    spitz('r',3.66,1.8,0,.42,20,'dwood');quads([[(3.66,2.55,72),(3.66,1.47,72),(3.66,2.01,96)]],'ashlar');box(3.7,1.6,.16,.84,0,2.4,'ashlar')
def foerder(x,y):
    t=(x,y,78)
    for a,b in((-.3,-.3),(.3,-.3),(-.3,.3),(.3,.3)):beam((x+a,y+b,0),(x+a*.25,y+b*.25,76),.02,'rust',4)
    for z,k in((18,.24),(36,.19),(54,.13)):
        c=[(x-k,y-k,z),(x+k,y-k,z),(x+k,y+k,z),(x-k,y+k,z)]
        for i in range(4):beam(c[i],c[(i+1)%4],.012,'rust',4);q=c[(i+1)%4];beam(c[i],(x+(q[0]-x)*.72,y+(q[1]-y)*.72,z+18),.008,'rust',4)
    for o in(-.04,.04):
        n=24;p=[(x+math.cos(i/n*6.283)*.19,y+o,80+math.sin(i/n*6.283)*.19/Z) for i in range(n+1)]
        for i in range(n):beam(p[i],p[i+1],.012,'iron',5)
        for i in range(0,n,4):beam(p[i],(x,y+o,80),.007,'iron',4)
    beam((x,y-.08,80),(x,y+.08,80),.025,'iron')
def kohle():
    foerder(1.4,.6);box(.18,.85,.85,.75,0,25,'brick');gx(.18,.85,.85,.75,25,13,'slate','brick');wins(.18,.85,.85,.75,9,3,2,.15,10,'lit','ashlar');beam((1.36,.6,87),(.75,1.2,34),.006,'iron',4)
    for a in((1.55,1.55,.28),(1.2,1.75,.2)):
        ball(a[0],a[1],-1,a[2],'coal',.85,3,.3,a[0])
        for i in range(26):q=R.random()*6.28;w=a[2]*(.5+.6*R.random());rock(a[0]+math.cos(q)*w,a[1]+math.sin(q)*w,.12,'coal')
    box(.95,.1,.2,.35,3,7,'iron')
def esse(x,y,h,r=.15,mt='brick'):
    lathe(x,y,[(r*1.3,0),(r*1.3,10),(r,12),(r*.68,h-5),(r*.82,h-4),(r*.82,h),(r*.5,h),(r*.5,h-6)],mt,26);lathe(x,y,[(r*.76,h*.75),(r*.75,h*.75+2)],'iron',26)
def sheddach(x,y,w,d,z,h,n,wall):
    s=w/n
    for i in range(n):
        a=x+i*s;slope((a,y+d,z),(a,y,z),(a+s*.98,y,z+h),(a+s*.98,y+d,z+h),'slate',4);quads([[(a+s,y+d,z),(a+s,y,z),(a+s,y,z+h),(a+s,y+d,z+h)]],'bglass');quads([[(a,y+d,z),(a+s,y+d,z),(a+s,y+d,z+h)]],wall)
        for k in range(7):box(a+s-.01,y+d*k/6-.012,.025,.024,z,h,'iron')
def stahl():
    pave(.02,.02,2.96,2.96,'gravel',.8);box(.2,.95,2.3,1.65,0,40,'brick');wins(.2,.95,2.3,1.65,12,7,4,.2,17,'lit','ashlar',.6,cross=True);box(.17,.92,2.36,1.71,38,3,'ashlar');sheddach(.2,.95,2.3,1.65,41,17,3,'brick');esse(.5,.5,112);esse(1.15,.45,98)
    lathe(2.0,.5,[(.34,0),(.36,14),(.24,44),(.2,66),(.26,68),(.14,74)],'iron',28)
    for z in(16,30,46,60):lathe(2.0,.5,[(.37-.0025*z,z),(.37-.0025*z,z+1.6)],'rust',28)
    beam((2.0,.5,72),(1.5,.9,48),.05,'rust');beam((2.3,.6,0),(2.05,.9,64),.02,'iron',4);box(2.52,1.4,.4,.35,0,8,'iron');box(2.56,1.44,.32,.27,7.4,1.2,'glow')
    for i in range(4):beam((2.6,1.95+i*.09,3),(2.6,2.85,3) if 0 else (2.9,1.95+i*.09,3),.03,'steel')
    ball(2.7,2.55,0,.22,'ore',.7,3,.3,1)
def konserve():
    box(.17,.17,1.56,1.46,0,4,'stone');box(.2,.2,1.5,1.4,4,32,'brick');wins(.2,.2,1.5,1.4,12,5,5,.17,14,'glass','ashlar',.25);box(.17,.17,1.56,1.46,34,2.4,'ashlar');sheddach(.2,.2,1.5,1.4,36.4,13,3,'brick');esse(.15,.12,84,.1);door('l',.85,1.6,.3,15,'teal','ashlar',2)
    for a,b,z in((.3,1.76,0),(.44,1.78,0),(.37,1.77,8),(1.45,1.76,0),(1.59,1.78,0),(1.73,1.75,0)):lathe(a,b,[(.06,0),(.06,7.6),(.055,7.6),(0,7.4)],'steel',18,z);lathe(a,b,[(.0605,2),(.0605,5.6)],'red',18,z)
    crate(1.78,1.3,.16)
def hospital():
    pave(1.35,1.3,1.6,1.6,'grass',1);box(.27,.27,2.46,.96,0,4,'stone');box(.3,.3,2.4,.9,4,54,'white')
    for z in(8,24,41):wins(.3,.3,2.4,.9,z,8,3,.15,11,'glass','white',.12)
    gx(.3,.3,2.4,.9,58,20,'dtile','white',.08);box(.3,1.2,.95,1.5,0,41,'white')
    for z in(8,25):wins(.3,1.2,.95,1.5,z,3,5,.15,11,'glass','white',.12)
    gy(.3,1.2,.95,1.5,41,17,'dtile','white',.08);x,y,z=2.0,1.22,60;box(1.75,1.1,.5,.14,0,70,'white');box(1.96,1.24,.08,.02,48,18,'red');box(1.86,1.24,.28,.02,53.8,6.5,'red');door('l',1.86,1.24,.28,18,'glass','ashlar');flat=box(1.7,1.24,.6,.25,20,1.6,'ashlar')
    for a in((1.65,1.85),(2.6,1.9),(2.6,2.65)):tree(*a,.55,'l2')
    box(1.95,1.3,.1,1.65,1,.5,'slab');bush(1.6,2.6,.13,'leaf',260,'flower')
def dampf():
    pave(.02,.02,2.96,2.96,'gravel',.8);box(.17,1.07,2.56,1.66,0,5,'stone');box(.2,1.1,2.5,1.6,5,42,'brick')
    for i in range(7):box(.2+i*.408,2.69,.055,.045,5,42,'brick')
    for i in range(6):win('l',.285+i*.408,2.7,10,.25,29,'lit' if i%2 else 'glass','ashlar')
    for i in range(4):win('r',2.7,1.18+i*.39,10,.25,29,'lit' if i==1 else 'glass','ashlar')
    box(.14,1.04,2.62,1.72,47,4,'ashlar');box(.22,1.12,2.46,1.56,51,.8,'slate');box(.7,1.5,1.5,.8,51,8,'brick');gx(.7,1.5,1.5,.8,59,10,'slate','brick',.05,4)
    for i in range(3):esse(.55+i*.8,.55,130,.18);beam((.55+i*.8,.55,30),(.55+i*.8,1.2,30),.08,'rust')
    box(2.76,.5,.2,.4,0,9,'steel')
    for i in range(3):beam((2.86,.58+i*.12,9),(2.86,.58+i*.12,14),.015,'ashlar')
    ball(.35,2.86,-1,.14,'coal',.8,2,.3,2)
def bahnhof():
    pave(0,0,2.45,4,'slab',2.4);box(2.45,0,1.5,4,0,1.2,'gravel')
    for x in(2.62,3.3):
        for i in range(26):box(x-.06,.03+i*.155,.46,.07,1.2,1.2,'dbeam')
        for k in(0,.32):box(x+k,0,.022,4,2.4,1.8,'steel')
    box(.27,.37,1.46,3.16,2,4,'stone');box(.3,.4,1.4,3.1,6,36,'ybrick');wins(.3,.4,1.4,3.1,12,3,8,.21,20,'glass','ashlar',.3);box(.26,.36,1.48,3.18,40,3,'ashlar');gy(.3,.4,1.4,3.1,43,29,'slate','ybrick',.08,8);uhr('l',1.0,3.5,54,.15);door('l',.85,3.5,.3,20,'dwood','ashlar',2)
    for i in range(7):y=.5+i*.48;beam((2.25,y,2),(2.25,y,29),.018,'iron');beam((2.25,y,22),(1.95,y,29),.01,'iron')
    slope((2.42,3.55,27),(2.42,.35,27),(1.7,.35,33),(1.7,3.55,33),'copper',4)
    def wag(y,l,mt):
        box(3.27,y,.42,l,8,17,mt);box(3.25,y-.02,.46,l+.04,25,2,'slate')
        for i in range(5):win('r',3.69,y+.06+i*l/5,14,l/5-.09,7,'lit' if i%2 else 'glass','ashlar',False,False)
        for a in(.12,l-.12):beam((3.7,y+a,6),(3.72,y+a,6),.07,'iron',16)
    wag(.15,.95,'teal');wag(1.2,.95,'teal');box(3.29,2.3,.38,.45,7,20,'red');box(3.27,2.28,.42,.49,27,2,'dark');beam((3.48,2.72,15),(3.48,3.55,15),.15,'iron',22);lathe(3.48,3.4,[(.05,20),(.045,30),(.07,33)],'iron',16);lathe(3.48,3.05,[(.06,20),(.06,25),(0,28)],'gold',16)
    for a in(2.75,3.0,3.25,3.45):beam((3.62,a,6),(3.66,a,6),.085,'red',18)
def wind():
    cyl(.5,.5,.16,0,2.4,'concrete');lathe(.5,.5,[(.075,2),(.035,104)],'panel',24);beam((.42,.58,106),(.62,.38,106),.045,'panel',14)
def solar():
    for i in range(4):
        y=.18+i*.7
        for k in range(5):x=.25+k*.62;beam((x,y+.08,0),(x,y+.08,15),.013,'steel',5);beam((x,y+.44,0),(x,y+.44,5),.013,'steel',5)
        for k in range(4):
            a=.17+k*.67;quads([[(a,y+.5,4),(a+.65,y+.5,4),(a+.65,y,18),(a,y,18)]],'solar');beam((a,y+.5,4),(a+.65,y+.5,4),.008,'steel',4);beam((a,y,18),(a+.65,y,18),.008,'steel',4);beam((a+.655,y+.5,4),(a+.655,y,18),.008,'steel',4)
    box(2.7,2.72,.2,.2,0,9,'panel')
def elektro():
    pave(0,0,3,3,'asphalt',.8);box(.2,.3,2.6,2.3,0,36,'panel');box(.18,.28,2.64,2.34,15,10,'bglass')
    for i in range(14):box(.2+i*.199,2.61,.02,.03,15,10,'panel');box(2.81,.3+i*.176,.03,.02,15,10,'panel')
    box(.17,.27,2.66,2.36,36,2.4,'steel')
    for i in range(3):box(.4+i*.5,.5,.35,.4,38,9,'steel');cyl(.575+i*.5,.7,.12,47,2,'iron')
    for i in range(4):quads([[(.4,1.42+i*.27,39),(1.8,1.42+i*.27,39),(1.8,1.2+i*.27,45),(.4,1.2+i*.27,45)]],'solar')
    box(2.05,.6,.6,1.1,38,17,'teal');box(1.2,2.6,.6,.2,0,14,'bglass');box(1.1,2.6,.8,.3,14,2,'panel');beam((2.9,.3,0),(2.9,.3,22),.02,'steel')
    for x in(.35,2.5):bush(x,2.8,.1,'leaf2',160)
def uni():
    pave(0,0,3,3,'slab',.8);box(1.35,1.5,1.55,1.4,.8,.8,'grass');box(.3,.3,2.4,1.1,0,50,'panel')
    for z in(6,19,32):box(.32,1.38,2.36,.035,z,8.5,'bglass');box(2.68,.33,.035,1.04,z,8.5,'bglass')
    for i in range(12):box(.32+i*.215,1.39,.018,.05,0,50,'panel')
    box(.3,1.4,1,1.35,0,76,'brick')
    for z in(8,25,42,59):wins(.3,1.4,1,1.35,z,4,5,.13,11,'glass','white',.2)
    box(.27,1.37,1.06,1.41,76,3,'ashlar');lathe(2.1,.85,[(.4,50),(.4,56)],'panel',32);dome(2.1,.85,.4,56,'panel',.95);beam((2.1,.85,66),(2.32,1.08,76),.05,'steel',12);tree(1.75,1.95,.6,'l2');tree(2.55,2.5,.65,'leaf');tree(2.6,1.75,.5,'l2');box(1.95,1.5,.1,1.45,1.5,.4,'slab')
def park():
    pave(.04,.04,1.92,1.92,'grass',1);box(.87,.04,.26,1.92,1,.5,'gravel');box(.04,.87,1.92,.26,1,.5,'gravel');lathe(1,1,[(.32,1),(.32,6),(.27,6),(.27,4)],'marble',30);lathe(1,1,[(.27,4.5),(0,4.51)],'water',30);lathe(1,1,[(.04,4),(.03,12),(.1,14),(0,15)],'marble',18)
    for i in range(6):
        a=i*1.047;p=[(1+math.cos(a)*q,1+math.sin(a)*q,16+q*40-q*q*330) for q in(0,.05,.1,.15,.19)]
        for j in range(4):beam(p[j],p[j+1],.006,'panel',5)
    for a in((.42,.42,.85,'leaf'),(1.58,.42,.75,'l2'),(.42,1.58,.7,'l2'),(1.6,1.6,.7,'leaf')):tree(*a)
    for a in((.72,.25),(1.28,.25),(.25,1.28),(1.75,1.28),(1.28,1.78),(.72,1.75)):bush(*a,.08,'leaf',160,'flower')
    for a in((.72,.8),(1.2,1.2)):box(*a,.05,.22,1,3.4,'wood')
def fusion():
    pave(0,0,4,4,'concrete');box(.3,.3,3.4,3.4,0,15,'panel')
    for i in range(18):box(.4+i*.185,3.69,.12,.02,4,7,'lit' if i%3 else 'bglass');box(3.69,.4+i*.185,.02,.12,4,7,'lit' if i%3 else 'bglass')
    cyl(2,2,1.4,15,14,'steel',seg=56);n=64;R1=1.02;r=.3
    V=[(2+(R1+r*math.cos(b/16*6.283))*math.cos(a/n*6.283),2+(R1+r*math.cos(b/16*6.283))*math.sin(a/n*6.283),38+r*math.sin(b/16*6.283)/Z) for a in range(n) for b in range(16)];F=[(a*16+b,((a+1)%n)*16+b,((a+1)%n)*16+(b+1)%16,a*16+(b+1)%16) for a in range(n) for b in range(16)];mesh(V,F,'cyan',None,True)
    for i in range(16):
        a=i/16*6.283;q=[(2+(R1+.36*math.cos(b/20*6.283))*math.cos(a),2+(R1+.36*math.cos(b/20*6.283))*math.sin(a),38+.36*math.sin(b/20*6.283)/Z) for b in range(21)]
        for j in range(20):beam(q[j],q[j+1],.055,'copper' if i%2 else 'steel',6)
    lathe(2,2,[(.5,20),(.42,40),(.36,86),(.44,90),(.44,96)],'panel',36);dome(2,2,.4,96,'cyan',.9)
    for a in range(4):q=a*1.571+.785;beam((2+math.cos(q)*.4,2+math.sin(q)*.4,80),(2+math.cos(q)*1.45,2+math.sin(q)*1.45,28),.045,'steel',10)
    for a,b in((.6,.6),(3.4,.6),(.6,3.4),(3.4,3.4)):lathe(a,b,[(.22,15),(.15,36),(.18,56),(.14,56)],'concrete',28)
def hafen():
    box(.15,.15,1.35,1.0,0,3,'stone');box(.18,.18,1.3,.95,3,22,'wood');gx(.18,.18,1.3,.95,25,20,'tile','wood');door('l',.55,1.13,.45,18,'dark');win('r',1.48,.5,9,.18,8,'glass','beam')
    beam((1.6,1.55,0),(1.6,1.55,44),.04,'beam');beam((1.6,1.55,40),(1.95,1.9,54),.028,'beam');beam((1.6,1.55,22),(1.85,1.8,49),.02,'beam');beam((1.95,1.9,54),(1.95,1.9,18),.006,'linen',4);crate(1.87,1.82,.16,11)
    for a in((.15,1.45,.22),(.4,1.5,.18),(.2,1.5,.14)):crate(*a,0 if a[2]>.15 else 8)
    for a in((.8,1.6),(.96,1.62),(1.1,1.6)):barrel(*a)
    barrel(.88,1.62,10);sack(.62,1.8);sack(.75,1.83);flag(.3,.3,42,24,'teal');lathe(1.3,1.8,[(.1,0),(.13,1.5),(.1,3)],'linen',18)
def steg(ax):
    f=(lambda a,b,w,d,z,h,m:box(a,b,w,d,z,h,m)) if ax=='x' else (lambda a,b,w,d,z,h,m:box(b,a,d,w,z,h,m))
    for i in range(12):f(-.1+i*.1,.3,.09,.4,6+R.random()*.5,1.4,'wood')
    for x in(.05,.5,.98):
        for y in(.3,.7):a,b=(x,y) if ax=='x' else (y,x);beam((a,b,-4),(a,b,12),.032,'log')
def stegx():steg('x')
def stegy():steg('y')
def posten():
    box(.2,.2,1.05,.9,0,20,'log');
    for i in range(6):beam((.15,1.12,2+i*3.4),(1.3,1.12,2+i*3.4),.043,'log');beam((1.27,.15,2+i*3.4),(1.27,1.15,2+i*3.4),.043,'log')
    gx(.2,.2,1.05,.9,21,21,'thatch2','wood',.12,6);door('l',.55,1.14,.28,15);flag(1.65,.35,0,52,'red');mesh([(1.35,1.3,0),(1.85,1.3,0),(1.6,1.3,20),(1.35,1.85,0),(1.85,1.85,0),(1.6,1.85,20)],[(0,2,5,3),(1,2,5,4)],'linen')
    for a in((.2,1.45,.2),(.44,1.5,.16)):crate(*a)
    barrel(.75,1.6);barrel(.9,1.65);sack(1.1,1.6);logs(.3,1.75,.5,3,'x',.035)
def reihen(mt,h,n,post,fr=None):
    ground(.06,.06,2.88,2.88,'soil')
    for j in range(7):
        x=.55+j*.36 if j>1 else .35+j*.36
        y0=1.45 if j<3 else .2
        if post:
            for y in np.arange(y0,2.85,.42):beam((x,y,0),(x,y,h/Z*1.15),.011,'beam',5)
        L=2.82-y0;m=int(n*L);rng=np.random.default_rng(j);P=np.stack([x+(rng.random(m)-.5)*.17,y0+rng.random(m)*L,.05+rng.random(m)*h],1);leaves(P,.034,mt,.7)
        if fr:
            for i in range(int(14*L)):ball(x+(R.random()-.5)*.17,y0+R.random()*L,(.05+R.random()*h*.8)/Z,.018,fr,1.2,1)
def wein():
    reihen('vine',.26,900,True,'berry');box(.2,.25,.95,.85,0,20,'white');gy(.2,.25,.95,.85,20,17,'tile','white');door('l',.55,1.1,.26,14);win('r',1.15,.6,8,.16,8,'dark','beam');barrel(.95,1.25);barrel(.78,1.28);tree(.12,1.25,.55,'cyp')
def gewuerz():
    reihen('leaf2',.2,1100,False,'red');box(.2,.25,.95,.85,0,16,'wood');gx(.2,.25,.95,.85,16,22,'thatch','wood',.14,6);door('l',.5,1.1,.3,13,'dark')
    for i,q in enumerate(('red','yellow','clay')):lathe(1.0+i*.0,1.25,[(0,0)],q,8) if 0 else (ball(.35+i*.24,1.27,1,.09,q,.9,2))
    tree(1.5,.25,.8,'palm')
def kaffee():
    reihen('coffee',.27,1300,False,'berry');box(.2,.25,.95,.85,0,20,'panel');gx(.2,.25,.95,.85,20,15,'dtile','panel',.14,6)
    for i in range(4):beam((.12+i*.37,1.25,0),(.12+i*.37,1.25,16),.014,'white')
    door('l',.55,1.1,.24,14);sack(.9,1.27);sack(1.05,1.25);sack(.97,1.25,8);tree(1.5,.25,.85,'palm')
def wald(k):
    S=[[(.3,.3,1,'fir'),(.75,.4,1.05,'leaf'),(.35,.78,1.05,'fir')],[(.45,.3,1.1,'leaf'),(.22,.7,.9,'l2'),(.75,.75,1.1,'leaf')],[(.65,.3,1.15,'fir'),(.28,.6,1.1,'l2'),(.78,.78,.8,'leaf')],[(.3,.35,.95,'fir'),(.68,.62,1.3,'fir')],[(.5,.5,1.35,'leaf')],[(.3,.3,.95,'l2'),(.7,.65,1.1,'fir'),(.25,.82,.7,'leaf')]][k]
    for a,b,s,q in S:tree(a,b,s*1.3,q)
    for i in range(5):bush(R.random()*.9+.05,R.random()*.9+.05,.09,'leaf',130)
def palmen(k):
    for t in [[(.35,.35,1.05),(.7,.7,.85)],[(.5,.45,1.2),(.2,.75,.8),(.8,.25,.75)],[(.65,.55,1.0)]][k]:tree(*t,'palm')
    for i in range(4):bush(R.random()*.9+.05,R.random()*.9+.05,.1,'palm',200)
def zyp(k):
    if k:tree(.35,.4,1.05,'cyp');tree(.7,.65,.8,'cyp')
    else:tree(.5,.5,.8,'l2');bush(.2,.75,.12,'leaf2',220)
def fels(k,m='rock'):
    for a in [[(.42,.4,1.35),(.72,.7,.9),(.3,.8,.6)],[(.55,.35,1.05),(.38,.7,1.3),(.82,.75,.6)]][k]:rock(*a,'rock' if m=='rock' or R.random()<.35 and a[2]<1 else m,sz=1)
    for i in range(6):rock(R.random(),R.random(),.13+.1*R.random(),m)
def rumpf(L,W,h,mt,stern=.5,deck='wood',bow=1.35):
    n=16;V=[];F=[];m=5
    for i in range(n+1):
        t=i/n*2-1;w=W*(max(0,1-abs(t)**(2.2 if t>0 else 5))**.7*(1 if t>0 else 1-.25*abs(t)));z=h*(1+.45*t*t*(bow if t>0 else 1.1))
        for j in range(m):q=j/(m-1);V.append((t*L,-w*(.72+.28*q),z*q-1 if j else -1))
        for j in range(m):q=1-j/(m-1);V.append((t*L,w*(.72+.28*q),z*q-1 if j<m-1 else -1))
    k=2*m
    for i in range(n):
        for j in range(k-1):F.append((i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j))
    F.append(tuple(range(k)));U=None;uv=[]
    for f in F:uv+=[(V[a][0],V[a][2]*Z) for a in f]
    mesh(V,F,mt,uv);D=[];G=[]
    for i in range(n+1):t=i/n*2-1;w=W*.95*(max(0,1-abs(t)**(2.2 if t>0 else 5))**.7*(1 if t>0 else 1-.25*abs(t)));z=h*(1+.45*t*t*(bow if t>0 else 1.1))-3;D+=[(t*L,-w,z),(t*L,w,z)]
    for i in range(n):G.append((2*i,2*i+1,2*i+3,2*i+2))
    mesh(D,G,deck)
def segel(x,z0,z1,w,mt='linen',b=.16,st=None):
    n=10;V=[];F=[]
    for i in range(n+1):
        for j in range(n+1):u=i/n*2-1;v=j/n;V.append((x+b*(1-u*u*.6)*math.sin(v*math.pi)**.8,u*w*(.82+.18*(1-v)),z0+(z1-z0)*v))
    a=n+1
    for i in range(n):
        for j in range(n):F.append((i*a+j,i*a+j+1,(i+1)*a+j+1,(i+1)*a+j))
    if st:mesh(V,[f for k,f in enumerate(F) if (k//n)%4<2],mt,None,True);mesh(V,[f for k,f in enumerate(F) if (k//n)%4>=2],st,None,True)
    else:mesh(V,F,mt,None,True)
    beam((x,-w*.86,z1),(x,w*.86,z1),.014,'beam')
def schiff(e):
    if e==1:
        rumpf(.85,.2,9,'wood');beam((0,0,2),(0,0,58),.022,'beam');segel(.02,18,52,.42,'linen',.14,'red');beam((.75,0,15),(1.0,0,24),.02,'beam')
        for i in range(7):
            for s in(-1,1):beam((-.45+i*.15,s*.17,9),(-.5+i*.15,s*.42,0),.009,'beam',5)
        crate(-.5,-.08,.15,6);krug(-.2,.05,.8,6)
    elif e==2:
        rumpf(.85,.27,13,'dwood',bow=1);box(-.85,-.2,.4,.4,16,9,'wood');box(.5,-.14,.25,.28,16,6,'wood')
        for s in(-.2,.18):box(-.87,s,.44,.02,25,4,'beam')
        beam((0,0,2),(0,0,80),.026,'beam');segel(.02,26,70,.46,'linen',.17);beam((.7,0,18),(1.08,0,34),.018,'beam');box(.13,-.09,.01,.18,40,16,'red');flag(0,0,80,12,'red')
        for a in((-.3,-.1),(-.25,.08),(.25,0)):barrel(*a,11)
    elif e==3:
        rumpf(1.0,.24,12,'iron',bow=.8);box(-.7,-.17,1.0,.34,11,8,'panel');box(-.1,-.14,.3,.28,19,8,'white')
        for i in range(7):box(-.65+i*.13,.171,.06,.01,14,3,'glass')
        for x in(-.45,-.2):lathe(x,0,[(.06,19),(.055,42)],'red',18);lathe(x,0,[(.057,37),(.056,43)],'dark',18)
        beam((.6,0,10),(.6,0,50),.014,'beam');beam((-.85,0,12),(-.85,0,46),.014,'beam');crate(.35,-.1,.18,11)
    else:
        rumpf(1.25,.27,11,'red',bow=.5);box(-1.12,-.22,.28,.44,10,24,'panel');box(-1.0,-.24,.17,.48,29,3,'bglass');lathe(-1.05,0,[(.05,34),(.045,44)],'blue',14)
        for i in range(6):
            for j in range(2):
                for k in range(2+(i%2)):box(-.75+i*.29,-.2+j*.205,.27,.19,10+k*7.6,7.3,['teal','yellow','blue','red','panel','rust'][(i*5+j*3+k*7)%6])
NAMES={}
def add(n,sz,H,f,*a,**k):NAMES[n]=(sz,H,f,a,k)
for i,(H,f) in enumerate(((70,h1),(70,h2),(70,h3),(110,h4),(110,h5),(185,h6))):
    for v in(0,1):add(f'h{i+1}_{v}',2,H,f,v)
for i,(H,f) in enumerate(((95,z0),(110,z1),(165,z2),(180,z3),(175,z4))):add(f'z{i}_0',3,H,f)
for n,sz,H in(('holz',2,60),('sammler',2,60),('jaeger',2,75),('fischer',2,60),('stein',2,60),('feuer',1,45),('lager',2,70),('farm',3,60),('baecker',2,75),('lehm',2,45),('ziegel',2,60),('toepfer',2,60),('brunnen',1,50),('tempel',3,110),('biblio',2,105),('kontor',2,100),('schaf',3,50),('weber',2,80),('brauer',2,90),('erz',2,70),('kupfer',2,70),('schmied',2,75),('schule',2,100),('wache',1,105),('dom',4,215),('kohle',2,110),('stahl',3,130),('konserve',2,100),('hospital',3,100),('dampf',3,150),('bahnhof',4,90),('wind',1,130),('solar',3,40),('elektro',3,75),('uni',3,100),('park',2,60),('fusion',4,130),('hafen',2,75),('stegx',1,30),('stegy',1,30),('posten',2,70),('wein',3,60),('gewuerz',3,65),('kaffee',3,65)):add(n+'_0',sz,H,globals()[n])
for k in range(6):add(f'wald{k}_0',1,70,wald,k)
for k in range(3):add(f'palme{k}_0',1,75,palmen,k)
for k in range(2):add(f'zyp{k}_0',1,65,zyp,k)
for k in range(2):
    for m,q in(('fels','rock'),('ferz','ore'),('fkohle','coal'),('fkupfer','cu')):add(f'{m}{k}_0',1,50,fels,k,q)
for e in(1,2,3,4):
    for d in range(8):add(f's{e}{d}_0',0,(75,95,75,85)[e-1],schiff,e,rot=d)
if __name__=='__main__':
    import lib
    want=sys.argv[1].split(',') if len(sys.argv)>1 else ['all'];part=sys.argv[2] if len(sys.argv)>2 else None
    if len(sys.argv)>3:lib.SAMPLES=int(sys.argv[3])
    L=list(NAMES) if want==['all'] else [n for n in NAMES if n in want or n[:-2] in want or n[:-3] in want]
    if part and part!='-':a,b=map(int,part.split('/'));L=L[a::b]
    for n in L:
        if want==['all'] and os.path.exists(f'{OUT}/{n}.json'):continue
        sz,H,f,a,k=NAMES[n];R.seed(n[:2] if n[0]=='s' and not sz else n);reset()
        try:f(*a);shoot(n,sz,H,rot=-k['rot']*math.pi/4 if 'rot' in k else None);print('OK',n,flush=True)
        except Exception as e:
            import traceback;print('FEHLER',n,traceback.format_exc()[-500:],flush=True)
