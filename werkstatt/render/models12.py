# Aufträge: Fundstücke auf der Karte und Porträts der Bewohner
from lib import *
import lib,models4,schneelib
from models import rumpf,segel,krug
from models2 import mensch,b3,k3
import models11
def xfloss():
    for i in range(6):beam((-.42,-.30+i*.115,1.5),(.42,-.30+i*.115,1.5),.052,'log',9)
    for x in(-.28,.26):beam((x,-.36,4),(x,.34,4),.018,'thatch',6)
    beam((-.12,0,3),(-.10,0,46),.020,'beam');mesh([(-.10,.01,45),(-.10,.30,42),(-.10,.27,31),(-.10,.36,24),(-.10,.01,22)],[(0,1,2,3,4)],'linen')
    old=set(bpy.context.scene.collection.objects);mensch(.3,'blue','brn',arm='geh',s=1)
    M=Matrix.Translation(Vector((.16,.05,.10)))@Matrix.Rotation(-.8,4,'Z')@Matrix.Scale(1.25,4)
    for o in set(bpy.context.scene.collection.objects)-old:o.matrix_world=M@o.matrix_world
    crate(-.36,.06,.15,4);barrel(.02,-.20,4,.8)
def xwrack():
    old=set(bpy.context.scene.collection.objects);rumpf(.72,.24,12,'dwood');beam((-.02,0,2),(-.02,0,44),.024,'beam');beam((-.02,-.24,36),(-.02,.24,40),.013,'beam')
    mesh([(-.0,-.22,36),(.03,.05,38),(.05,.02,20),(.02,-.16,14)],[(0,1,2,3)],'linen');M=Matrix.Translation(Vector((0,0,-.06)))@Matrix.Rotation(.34,4,'X')@Matrix.Rotation(-.20,4,'Y')
    for o in set(bpy.context.scene.collection.objects)-old:o.matrix_world=M@o.matrix_world
    beam((.55,.42,.5),(.98,.56,.8),.035,'wood',8);beam((-.75,.35,.5),(-.45,.55,.6),.03,'wood',8);barrel(.62,-.48,-2,.9);crate(-.78,-.40,.17,-2)
def xflasche():
    old=set(bpy.context.scene.collection.objects);lathe(0,0,[(0,0),(.085,.5),(.095,3),(.095,12),(.05,17),(.034,19),(.034,24),(.042,24.2),(.042,25.5),(.03,25.6)],'flasche',24);cyl(0,0,.026,24.5,4,'cut');cyl(0,0,.045,3,10,'linen')
    M=Matrix.Translation(Vector((-.12,0,.0)))@Matrix.Scale(1.9,4)@Matrix.Rotation(1.0,4,'Y')@Matrix.Rotation(.2,4,'X')
    for o in set(bpy.context.scene.collection.objects)-old:o.matrix_world=M@o.matrix_world
def xtruhe():
    lathe(.5,.5,[(.46,0),(.40,3),(.30,4.5),(0,5)],'soil',26)
    for i in range(14):a=i*.449;ball(.5+math.cos(a)*.44,.5+math.sin(a)*.44,1,.05+.03*R.random(),'soil',.7,2,.5,i)
    box(.27,.34,.46,.30,3,13,'wood');
    for x in(.27,.47,.69):box(x-.004,.332,.05,.316,3,13.4,'gold')
    box(.30,.37,.40,.24,14,1.5,'dark')
    for i in range(46):ball(.32+R.random()*.36,.39+R.random()*.20,16.2+R.random()*3,.022,'gold',.6,1)
    for i,m in enumerate(('berry','teal','cyan')):ball(.38+i*.11,.50+i%2*.05,20,.028,m,1,1)
    old=set(bpy.context.scene.collection.objects);n=9
    for k in range(n):
        a0=math.pi*k/n;a1=math.pi*(k+1)/n;f=lambda a,x:(x,.49-math.cos(a)*.155,17+math.sin(a)*6);mesh([f(a0,.27),f(a0,.73),f(a1,.73),f(a1,.27)],[(0,1,2,3)],'wood');
        for x in(.268,.468,.688):mesh([f(a0,x),f(a0,x+.05),f(a1,x+.05),f(a1,x)],[(0,1,2,3)],'gold')
    p=Vector((0,-.335,17*Z));M=Matrix.Translation(p)@Matrix.Rotation(-1.15,4,'X')@Matrix.Translation(-p)
    for o in set(bpy.context.scene.collection.objects)-old:o.matrix_world=M@o.matrix_world
    beam((.88,.72,0),(.80,.62,30),.016,'beam',7);mesh([(.90,.68,0),(.98,.80,-1),(.92,.84,8),(.84,.74,9)],[(0,1,2,3)],'iron')
def feuer(x,y):
    for i in range(7):a=i*.9;rock(x+math.cos(a)*.15,y+math.sin(a)*.15,.16,'stone',i)
    for i in range(4):a=i*1.57+.4;beam((x+math.cos(a)*.11,y+math.sin(a)*.11,1),(x-math.cos(a)*.02,y-math.sin(a)*.02,10),.018,'log',6)
    for i in range(4):cone(x+(i%2-.5)*.05,y+(i//2-.5)*.05,.045,3,15+i*3,'glow' if i%2 else 'lit',8)
def xcamp():
    A=[(.25,.35),(.25,1.15),(1.05,1.15),(1.05,.35)];h=36
    mesh([(.2,.3,0),(1.1,.3,0),(1.1,.75,h),(.2,.75,h)],[(0,1,2,3)],'linen');mesh([(.2,1.2,0),(1.1,1.2,0),(1.1,.75,h),(.2,.75,h)],[(3,2,1,0)],'linen');mesh([(.2,.3,0),(.2,1.2,0),(.2,.75,h)],[(0,1,2)],'linen');mesh([(1.1,.3,0),(1.1,.62,0),(1.1,.75,h)],[(0,1,2)],'linen');mesh([(1.1,1.2,0),(1.1,.92,0),(1.1,.75,h)],[(0,1,2)],'linen');mesh([(1.06,.55,0),(1.06,.98,0),(1.06,.75,h-3)],[(0,1,2)],'dark')
    for y0,y1 in((.24,.80),(1.26,.70)):beam((1.11,y0,0),(1.11,y1,h+5),.014,'beam',6)
    feuer(1.50,1.30);logs(1.35,.45,.34,3,'y',.035);old=set(bpy.context.scene.collection.objects);mensch(0,'red','brn',arm='halt',sitz=True)
    M=Matrix.Translation(Vector((1.12,-1.62,-.06)))@Matrix.Rotation(.7,4,'Z')@Matrix.Scale(1.2,4)
    for o in set(bpy.context.scene.collection.objects)-old:o.matrix_world=M@o.matrix_world
    beam((.98,1.62,2),(1.22,1.70,2),.05,'log',9);sack(.35,1.5)
def xschaf():
    for x,y,a in((.45,.55,.3),(1.15,.45,2.2),(.85,1.15,4.0),(1.55,1.25,1.1)):sheep(x,y,a)
    bush(.35,1.45,.16,'leaf2',260);bush(1.7,.5,.13,'leaf',200)
def xstern():
    lathe(1,1,[(.88,0),(.70,5),(.56,6),(.36,1.2),(0,.4)],'soil',36)
    for i in range(26):a=i*.77;q=.55+R.random()*.38;rock(1+math.cos(a)*q,1+math.sin(a)*q,.10+.13*R.random(),'coal' if i%3 else 'rock',i)
    ball(1,1,9,.25,'coal',.95,3,.7,5)
    for i in range(9):a=i*.7;ball(1+math.cos(a)*.17,1+math.sin(a)*.17,8+5*math.sin(i*2.1),.055,'cyan',1,2,.6,i)
    for i in range(5):a=i*1.3+.4;ball(1+math.cos(a)*.42,1+math.sin(a)*.42,2.4,.030,'cyan',1,1,.5,i)
D={'xfloss_0':(0,60,xfloss),'xwrack_0':(0,72,xwrack),'xflasche_0':(0,40,xflasche),'xtruhe_0':(1,60,xtruhe),'xcamp_0':(2,70,xcamp),'xschaf_0':(2,50,xschaf),'xstern_0':(2,50,xstern)}
# ---- Porträts: Figuren wie aus Ton, Kopfradius 1, Blick nach vorn (+y)
def K(x,y,z,r,m,sz=1,sub=4,rough=0,seed=0,sx=1,sy=1):
    o=ball(0,0,0,r,m,sz,sub,rough,seed);o.scale=(sx,sy,1);o.location=(x,-y,z);return o
def T(a,b,r,m,r2=None,seg=14):return b3(a,b,r,m,r2,seg)
def zug(P,r,m,r2=None):
    n=len(P)-1
    for i in range(n):
        ra=r+((r2 if r2 is not None else r)-r)*i/n;rb=r+((r2 if r2 is not None else r)-r)*(i+1)/n;T(P[i],P[i+1],ra,m,rb);K(*P[i],ra,m,1,2)
    K(*P[-1],r2 if r2 is not None else r,m,1,2)
def L(P,m,seg=40,x=0,y=0,sm=True):return lathe(x,y,[(r,z/Z) for r,z in P],m,seg,0,sm)
def schale(r,m,vorn=.35,unten=-.2,k=1.06,sz=1.05,y0=0,z0=0,rough=0,seed=0):
    "Haarkappe: Kugel, vorn und unten abgeschnitten"
    import bmesh
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=5,radius=1)
    for v in b.verts:v.co*=1+rough*(noise.noise(v.co*2.2+Vector((seed,0,0)))+.5*noise.noise(v.co*5+Vector((0,seed,0))))
    weg=[v for v in b.verts if (-v.co.y>vorn+max(0,v.co.z-.45)*1.3) or v.co.z<unten-(.55 if -v.co.y<-.3 else 0)]
    bmesh.ops.delete(b,geom=weg,context='VERTS')
    for v in b.verts:v.co=Vector((v.co.x*r*k,v.co.y*r*k-y0,v.co.z*r*k*sz+z0))
    me=bpy.data.meshes.new('h');b.to_mesh(me);b.free();me.materials.append(MATS[m]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=obj(me);s=o.modifiers.new('d','SOLIDIFY');s.thickness=.10;s.offset=1;return o
def kopf(haut='haut1',haar='h_braun',braue=None,alt=0,kind=0,frau=0,mund=.0,bart=None,brille=0,nase=.16):
    e=1.12 if kind else 1
    K(0,0,0,1,haut,1.08,5,sx=.93,sy=.95);K(0,.12,-.42,.74,haut,.86,4,sx=.96)
    for s in(-1,1):
        K(s*.93,-.05,-.12,.19,haut,1.25,3,sx=.6);K(s*.34,.845,.03,.115*e,'auge',1.3,3,sy=.6);K(s*.34+.035,.918,.075,.034*e,'weissg',1,2)
        K(s*.52,.70,-.32,.20,'wange',.75,3,sy=.45)
        zug([(s*.50,.80,.33-(.03 if alt else 0)),(s*.36,.875,.385),(s*.20,.90,.35)],.040 if frau or kind else .058,braue or haar)
        if frau:zug([(s*.47,.80,.10),(s*.35,.875,.195),(s*.22,.90,.14)],.022,'auge')
    K(0,.98,-.17,nase,haut,.95,3)
    zug([(-.22,.86,-.48),(-.11,.905,-.545-mund*.3),(0,.92,-.56-mund*.4),(.11,.905,-.545-mund*.3),(.22,.86,-.48)],.030,'lippe')
    if alt:
        for s in(-1,1):zug([(s*.62,.63,-.02),(s*.70,.55,-.10)],.012,'lippe');zug([(s*.30,.88,-.28),(s*.36,.80,-.42)],.014,'wange')
    if brille:
        for s in(-1,1):
            for i in range(18):a=i*.349;b=(i+1)*.349;T((s*.35+math.cos(a)*.235,.97,.03+math.sin(a)*.235),(s*.35+math.cos(b)*.235,.97,.03+math.sin(b)*.235),.026,'gold',None,8)
            T((s*.585,.96,.06),(s*.95,.05,.08),.020,'gold')
        T((-.12,.99,.06),(.12,.99,.06),.022,'gold')
    if bart in('voll','lang'):
        for i in range(-7,8):
            a=i*.205;x=math.sin(a)*.86;y=math.cos(a)*.62+.12;K(x,y,-.52-.30*math.cos(a*.9),.25,haar,1.15,3,.35,i)
        for i in range(-4,5):x=i*.13;K(x,.78-.02*i*i,-.86-(.0 if bart=='voll' else .34),.24,haar,1.3,3,.4,i+20)
        if bart=='lang':
            for i in range(-2,3):K(i*.12,.68,-1.5,.20,haar,1.6,3,.4,i+40)
    if bart in('voll','lang','schnauz'):
        for s in(-1,1):zug([(s*.05,1.0,-.36),(s*.22,.95,-.40),(s*.42,.82,-.50 if bart!='schnauz' else -.44)],.105,haar,.045)
def leib(m,kragen=None,breit=1,m2=None,frau=0):
    L([(1.55*breit,-3.3),(1.52*breit,-2.7),(1.38*breit,-2.15),(1.05*breit,-1.62),(.62,-1.38),(.42,-1.28),(.40,-1.0)],m)
    o=bpy.context.scene.collection.objects[-1];o.scale=(1,.72,1)
    for s in(-1,1):K(s*1.22*breit,0,-2.35,.55,m,1.35,4,sy=.9)
    T((0,0,-1.45),(0,.02,-.75),.37,HAUT[0])
    if kragen:L([(.62,-1.44),(.60,-1.20),(.47,-1.14),(.42,-1.2)],kragen)
HAUT=['haut1']
def haut(n):HAUT[0]=n;return n
def dutt(m,y=-.55,z=.95,r=.42):K(0,y,z,r,m,.95,4,.10,3)
def knopf(m,n=3):
    for i in range(n):K(0,.98-.02*i+.10*i,-1.95-i*.38,.075,m,1,3,sy=.6)
def alma():
    h=haut('haut1');leib('purp','linen');kopf(h,'h_weiss',alt=1,frau=1,mund=.2);schale(1,'h_weiss',.30,-.10,1.05,1.08,.06,.05,.05);dutt('h_weiss')
    L([(1.62,-3.2),(1.60,-2.6),(1.42,-2.0),(1.0,-1.55),(.66,-1.42)],'red');bpy.context.scene.collection.objects[-1].scale=(1.02,.78,1);K(0,.92,-1.72,.17,'gold',1,3)
def jorin():
    h=haut('haut2');leib('blue','linen',1.06);kopf(h,'h_grau',bart='voll',nase=.20);schale(1,'h_grau',.10,-.15,1.03,1.02,.05)
    L([(1.04,.42),(1.10,.55),(1.16,.85),(1.12,1.12),(.8,1.28),(0,1.33)],'dark2');L([(1.06,.40),(1.09,.42),(1.09,.62),(1.06,.64)],'gold')
    K(0,.86,.46,.62,'dark2',.12,4,sx=1.25,sy=.95);K(0,1.09,.80,.15,'gold',1,3,sy=.4)
def hedda():
    h=haut('haut3');leib('ochre2','linen');kopf(h,'h_schwarz',frau=1,mund=.15);schale(1,'red',.42,-.05,1.07,1.06,.04,.05);K(0,-1.02,.05,.26,'red',.9,3)
    for s in(-1,1):zug([(s*.62,.80,-1.55),(s*.62,1.10,-2.2),(s*.62,1.20,-3.2)],.13,'brn')
    K(0,1.16,-3.0,.80,'brn',1.0,4,sy=.35);T((1.02,.98,-3.2),(.86,1.05,-2.15),.05,'wood');K(1.10,1.0,-2.1,.07,'gold')
def till():
    h=haut('haut2');leib('grn','brn',1.03);kopf(h,'h_rot',bart='schnauz',nase=.18);schale(1,'h_rot',.05,-.25,1.04,1.02,.05)
    L([(1.75,.52),(1.72,.56),(1.05,.60),(1.0,1.15),(.72,1.52),(0,1.58)],'grn2');L([(1.06,.60),(1.08,.62),(1.06,.80),(1.03,.82)],'brn');zug([(.98,.25,.72),(1.18,.05,1.3),(1.10,-.25,1.85)],.09,'red',.02)
def ida():
    h=haut('haut1');leib('teal','weissg');kopf(h,'h_braun',frau=1,brille=1,mund=.1);schale(1,'h_braun',.34,-.05,1.06,1.06,.05,.04,.03);dutt('h_braun',-.35,1.12,.46);knopf('gold')
def bruno():
    h=haut('haut1');leib('weissg','red',1.14);kopf(h,'h_braun',bart='schnauz',nase=.20,mund=.2);schale(1,'h_braun',.05,-.25,1.03,1.0,.05);L([(1.02,.45),(1.05,.50),(1.05,.85),(1.0,.90)],'weissg')
    for i in range(9):a=i*.698;K(math.cos(a)*.62,math.sin(a)*.62,1.18,.52,'weissg',.85,4)
    K(0,0,1.45,.62,'weissg',.7,4);knopf('red')
def selma():
    h=haut('haut4');leib('weissg','teal');kopf(h,'h_schwarz',frau=1,mund=.15);schale(1,'h_schwarz',.30,-.10,1.08,1.06,.05,.04,.10)
    for i in range(26):a=i*2.4;q=.35+.65*((i%5)/5);K(math.cos(a)*q*1.0,-.45+math.sin(a)*q*.65,.55+.62*(1-q*.6),.36,'h_schwarz',1,3,.3,i)
    L([(1.10,.30),(1.12,.34),(1.10,.56),(1.07,.58)],'teal');bpy.context.scene.collection.objects[-1].rotation_euler=(-.20,0,0)
    zug([(-.55,.72,-1.42),(-.42,1.05,-2.0),(0,1.16,-2.35),(.42,1.05,-2.0),(.55,.72,-1.42)],.05,'dark2');K(0,1.24,-2.55,.18,'steel',1,3,sy=.5)
def nino():
    h=haut('haut2');leib('yellow','linen',.80);kopf(h,'h_braun',kind=1,mund=.4,nase=.12);schale(1,'h_braun',.30,-.20,1.06,1.05,.05,.03,.06)
    for i in range(24):a=i*2.4;q=.25+.75*(i%6)/6;K(math.cos(a)*q*.86,math.sin(a)*q*.75-.08,.78+.42*(1-q),.28,'h_braun',1,3,.55,i)
def nela():
    h=haut('haut2');leib('ochre2','dark2');kopf(h,'h_rot',frau=1,mund=.25);schale(1,'h_rot',.32,-.15,1.06,1.06,.05,.04,.05)
    for s in(-1,1):zug([(s*.90,-.25,-.35),(s*1.10,.05,-.9),(s*1.05,.45,-1.5),(s*1.0,.70,-2.1)],.20,'h_rot',.10);K(s*1.0,.70,-2.05,.12,'teal')
    L([(1.09,.56),(1.12,.58),(1.12,.72),(1.09,.74)],'brn')
    for s in(-1,1):o=K(s*.36,.93,.70,.29,'brn',1,4,sy=.55);K(s*.36,1.05,.71,.22,'bglass',1,4,sy=.45)
def oskar():
    h=haut('haut1');leib('dark2','red',1.1);kopf(h,'h_schwarz',bart='schnauz',nase=.19);schale(1,'h_schwarz',.05,-.25,1.03,1.0,.05);K(0,-.10,.72,1.22,'brn',.42,4,sy=1.0);K(0,.86,.52,.70,'brn',.13,4,sx=1.1,sy=.8);K(0,-.1,1.24,.09,'brn')
    zug([(-.25,.92,-1.35),(0,1.02,-1.55),(.25,.92,-1.35)],.16,'red')
def runhild():
    h=haut('haut0');leib('blue','wool',1.08);kopf(h,'h_blond',frau=1);schale(1,'h_blond',.30,-.10,1.06,1.05,.05,.04,.03)
    for s in(-1,1):
        P=[(s*.92,.10,-.30),(s*1.10,.35,-.85),(s*.98,.72,-1.45),(s*.85,.95,-2.1),(s*.80,1.05,-2.8)]
        for i in range(14):t=i/13*4;j=min(3,int(t));q=t-j;p=[P[j][k]+(P[j+1][k]-P[j][k])*q for k in range(3)];K(p[0]+(.05 if i%2 else -.05),p[1],p[2],.21,'h_blond',.95,3)
    for i in range(40):a=i*.157;K(math.cos(a)*1.35,math.sin(a)*.95,-1.52+.05*math.sin(i*3),.30,'wool',1,3,.4,i)
    L([(1.08,.50),(1.12,.52),(1.12,.72),(1.08,.74)],'gold')
    for i in range(8):a=i*.785+.39;cone(math.cos(a)*1.09,math.sin(a)*1.09,.13,.70/Z,(.42 if i in(0,1,2) else .30)/Z,'gold',12)
    K(0,1.12,.62,.11,'berry',1.2,3)
def nadim():
    h=haut('haut4');leib('teal','gold',1.06);kopf(h,'h_schwarz',bart='voll',nase=.19)
    for i in range(7):
        z=.48+i*.15;r=1.08+.14*math.sin((i+.6)/7*3.1);t=.10*(1 if i%2 else -1)
        n=26;pts=[(math.cos(a*.2417)*r,math.sin(a*.2417)*r*.98-.05,z+t*math.sin(a*.2417*1+i)) for a in range(n+1)];zug(pts,.155,'weissg')
    K(0,0,1.35,.86,'weissg',.45,4);K(0,1.16,.78,.17,'gold',1.2,3,sy=.5);K(0,1.27,.78,.10,'berry',1.2,3,sy=.6);zug([(0,1.14,.95),(.03,1.02,1.45),(.10,.80,1.95)],.10,'teal',.03)
def mei():
    h=haut('haut1');leib('red','gold');kopf(h,'h_schwarz',frau=1);schale(1,'h_schwarz',.36,-.02,1.06,1.07,.05,.05);dutt('h_schwarz',-.12,1.30,.44);T((-.75,-.12,1.30),(.75,-.05,1.45),.035,'gold');K(.80,-.05,1.46,.10,'berry');K(-.52,.30,1.0,.16,'flower',.8,3,.3,2)
    for s in(-1,1):K(s*.96,.02,-.42,.08,'gold')
    zug([(.15,.95,-1.35),(.40,1.0,-1.8),(.75,.92,-2.2)],.05,'gold')
def bertram():
    h=haut('haut0');leib('grn','weissg',1.2);kopf(h,'h_weiss',bart='schnauz',nase=.21,mund=.2);K(0,.18,-.62,.86,h,.72,4);schale(1,'h_weiss',.02,-.25,1.03,1.0,.05)
    L([(1.95,.50),(1.92,.55),(1.10,.62),(1.05,1.10),(.85,1.30),(0,1.36)],'thatch');L([(1.10,.62),(1.13,.64),(1.10,.84),(1.07,.86)],'red')
    for i in range(4):T((1.0,.60,.68),(1.25+i*.05,.65,1.35+i*.08),.018,'wheat');K(1.25+i*.05,.65,1.35+i*.08,.055,'wheat',2.4,2)
LEUTE=['alma','jorin','hedda','till','ida','bruno','selma','nino','nela','oskar','runhild','nadim','mei','bertram']
def neu():
    models4.neu();m=mat;m('flasche','#1e6e52','#3f9a74',rough=.08,bump=0)
    for n,a,b in(('haut0','#dba07e','#e6b190'),('haut1','#cf9470','#dba582'),('haut2','#b97c55','#c98d65'),('haut3','#96603f','#a8704c'),('haut4','#6d4128','#7e4f33')):m(n,a,b,rough=.55,bump=.03,scale=2,trans=.12)
    m('wange','#c9705a','#d07c64',rough=.6,bump=0,trans=.1);m('lippe','#8a3a30','#96443a',rough=.5,bump=0);m('auge','#120c0a',rough=.12,bump=0);m('weissg','#e8e2d4','#f7f3ea',rough=.7,bump=.05);m('grn2','#2f4a2c','#456640',bump=.15)
    for n,a,b in(('h_braun','#3a2114','#5c3822'),('h_schwarz','#0f0c0c','#241c1b'),('h_grau','#77706a','#a39b92'),('h_weiss','#c9c4bb','#ebe7df'),('h_rot','#7e2f12','#a94c1f'),('h_blond','#c08a35','#e2b75e')):m(n,a,b,rough=.6,bump=.7,scale=5,stretch=(5,5,1))
lib.mats=neu
GRUND={'alma':'#8a5a78','jorin':'#3f7488','hedda':'#a4683a','till':'#5d7a45','ida':'#3f8078','bruno':'#b08048','selma':'#6b8f98','nino':'#7d9a58','nela':'#8c6a50','oskar':'#6f6a68','runhild':'#5b7d98','nadim':'#c08f4c','mei':'#9a4a48','bertram':'#8aa05a'}
def portrait(n):
    s=bpy.context.scene
    for o in list(s.collection.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    globals()[n]()
    for t,p,e,c,g in(('AREA',(-4,-6,5),620,(1,.90,.76),3.5),('AREA',(5,-4,1.5),170,(.72,.86,1),4),('AREA',(2.5,5,4.5),480,(1,.82,.6),2)):
        l=bpy.data.lights.new('l',t);l.energy=e;l.color=c;l.size=g;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector((0,0,-.4))-Vector(p)).to_track_quat('-Z','Y').to_euler()
    b=next(q for q in s.world.node_tree.nodes if q.type=='BACKGROUND');b.inputs[1].default_value=.35
    c=bpy.data.cameras.new('c');c.lens=70;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;k=1 if len(n)%2 else -1;o.location=(k*2.6,-10.6,.75);o.rotation_euler=(Vector((0,0,-.32))-o.location).to_track_quat('-Z','Y').to_euler()
    s.view_settings.exposure=.1;s.render.resolution_x=s.render.resolution_y=320;os.makedirs(O+'/leute',exist_ok=True);s.render.filepath=O+f'/leute/{n}.png';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    O=lib.OUT;import traceback
    want=lambda n:len(sys.argv)<2 or any(n.startswith(q) for q in sys.argv[1].split(','))
    lib.SAMPLES=64
    for n in LEUTE:
        if not want(n):continue
        reset()
        try:portrait(n);print('OK',n,flush=True)
        except Exception:print('FEHLER',n,traceback.format_exc()[-600:],flush=True)
    for art in('tag','nacht','schnee'):
        lib.NACHT=art=='nacht';lib.SAMPLES=40 if art!='schnee' else 24
        for n,(sz,H,f) in D.items():
            if not want(n):continue
            R.seed(n);lib.NR.seed(n);reset()
            try:
                f()
                if art=='nacht':nachtlicht()
                if art=='schnee':schneelib.weiss_alles()
                lib.OUT=O if art=='tag' else O+'/'+art;shoot(n,sz,H,sc=2 if art=='tag' else 1);print('OK',art,n,flush=True)
            except Exception:print('FEHLER',art,n,traceback.format_exc()[-600:],flush=True)
