from lib import *
import lib,models
from models import tempelbau,mine,fach,spitz
def perlin(x,y,seed):
    rng=np.random.default_rng(seed);p=rng.permutation(256);p=np.concatenate([p,p]);a=rng.random(256)*6.283;gx_,gy_=np.cos(a),np.sin(a);xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);xf=x-xi;yf=y-yi;u=xf**3*(xf*(xf*6-15)+10);v=yf**3*(yf*(yf*6-15)+10)
    def g(i,j):h=p[p[(xi+i)&255]+((yi+j)&255)]&255;return gx_[h]*(xf-i)+gy_[h]*(yf-j)
    return (g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v
def fbm(x,y,s,o=5):return sum(perlin(x*2**i,y*2**i,s+i)*.55**i for i in range(o))
def ridge(x,y,s,o=6):
    r=0;w=1
    for i in range(o):v=(1-np.abs(perlin(x*2.03**i,y*2.03**i,s+i))*2)**2*w;r=r+v*.44**i;w=np.clip(v*1.4,0,1)
    return r
def berg(n,seed,H,snow=.62):
    k=int(34*n+40);e=.45;g=np.linspace(-e,n+e,k);X,Y=np.meshgrid(g,g);c=n/2;wx=fbm(X*.35,Y*.35,seed+50)*1.0;wy=fbm(X*.35+9,Y*.35,seed+60)*1.0
    dx=(X-c)/c;dy=(Y-c)/c;d=(np.abs(dx)**2.7+np.abs(dy)**2.7)**(1/2.7)+fbm(X*.5,Y*.5,seed+70)*.16;m=np.clip((1.0-d)/.98,0,1);m=m*m*(3-2*m)*.55+m*.45
    rg=np.random.default_rng(seed);r=ridge((X+wx*.8)*3.4/n+3,(Y+wy*.8)*3.4/n,seed);r=r/r.max()
    # mehrere Gipfel entlang eines Kamms
    an=rg.uniform(-.5,.5)-.785;ax,ay=math.cos(an),math.sin(an);pk=np.zeros_like(h0:=X*0);m1=np.clip(m*1.5,0,1)
    for i,(u,hh,ra) in enumerate(((0,1,.50),(-.27,.78,.42),(.27,.84,.42),(-.45,.5,.32),(.46,.52,.32),(.08,.6,.4),(-.12,.62,.4))):
        o=0 if i<5 else(.2 if i==5 else -.2);px=c+(ax*u-ay*o)*n+rg.normal()*n*.025;py=c+(ay*u+ax*o)*n+rg.normal()*n*.025
        q=np.hypot(X+wx*.55-px,Y+wy*.55-py)/(ra*n);q=q*(1+.35*fbm(X*.8+i*7,Y*.8,seed+i*11,4));pk=np.maximum(pk,hh*np.clip(1-q,0,1)**1.12)
    h=H*m1*(pk*(.72+.36*r)+.10*m*r);h+=m1*H*.055*(ridge(X*1.1,Y*1.1,seed+90,5)-.6)*np.clip(pk*4,0,1);h=np.maximum(h,0);h*=np.clip((1.02-d)/.1,0,1)
    gy_,gx_=np.gradient(h*1.0,g,g);sl=np.sqrt(gx_**2+gy_**2);top=h.max();t=h/top
    # Farbe nach Höhe und Steilheit
    nz=fbm(X*2.2,Y*2.2,seed+20);nf=fbm(X*7,Y*7,seed+30,3)
    lin=lambda q:np.array([(v/255)**2.2 for v in q])
    gr=lin((66,92,36));gr2=lin((86,108,46));rk=lin((128,120,108));rk2=lin((88,82,76));br=lin((132,108,78));sn=lin((238,242,248))
    mix=lambda a,b,w:a*(1-w[...,None])+b*w[...,None]
    grass=mix(gr*np.ones((*h.shape,3)),gr2,np.clip(.5+nz*1.3,0,1));strata=np.clip(.5+.5*np.sin(h*11+nz*3)+nf*.8,0,1);rock=mix(rk*np.ones((*h.shape,3)),rk2,strata*.75);rock=mix(rock,br,np.clip(nz*1.6,0,.55))
    wr=np.clip((sl-(1.0-.75*t)+nz*.6)/.35,0,1);wr=np.maximum(wr,np.clip((t-.36+nz*.12)/.12,0,1));C=mix(grass,rock,wr);ws=np.clip((t-snow+nz*.07)/.06,0,1)*np.clip((2.3-sl+nf*1.5)/.6,0,1);C=mix(C,sn,ws)
    V=np.stack([X.ravel(),-Y.ravel(),h.ravel()-.02],1);i=np.arange(k*k).reshape(k,k);F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);F=F[(h[:-1,:-1]+h[1:,1:]+h[1:,:-1]+h[:-1,1:]).ravel()>.004]
    me=bpy.data.meshes.new('berg');me.from_pydata(V.tolist(),[],F.tolist());at=me.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.concatenate([C.reshape(-1,3),np.ones((k*k,1))],1).ravel().astype('f'));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    M=bpy.data.materials.new('b');M.use_nodes=True;N=M.node_tree.nodes;L=M.node_tree.links;p=next(q for q in N if q.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=.9;a=N.new('ShaderNodeVertexColor');a.layer_name='c';nn=N.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=9;nn.inputs['Detail'].default_value=8;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],nn.inputs['Vector']);rp=N.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.3;rp.color_ramp.elements[0].color=(.62,.62,.62,1);rp.color_ramp.elements[1].position=.7;rp.color_ramp.elements[1].color=(1.12,1.12,1.12,1);L.new(nn.outputs[0],rp.inputs[0]);mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(a.outputs[0],mx.inputs[1]);L.new(rp.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],p.inputs['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.75;bp.inputs['Distance'].default_value=.06;L.new(nn.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],p.inputs['Normal']);me.materials.append(M);obj(me)
    rng=np.random.default_rng(seed);z=0
    for q in range(4000):
        a,b=rng.integers(8,k-8,2)
        if .02<t[a,b]<.4 and sl[a,b]<1.5-t[a,b]*1.6 and nz[a,b]>-.08:
            o0=len(bpy.context.scene.collection.objects);tanne(X[a,b],Y[a,b],h[a,b],.5+.3*rng.random());z+=1
            if z>n*n*1.1:break
def tanne(x,y,z,s):
    P=[];rng=np.random.default_rng(R.randrange(1<<30));h=1.0*s
    for i in range(6):t=i/6;rr=.27*s*(1-t)**.85+.02;m=int(80*(1-t)+18);a=rng.random(m)*6.283;q=rng.random(m)**.5*rr;P.append(np.stack([x+np.cos(a)*q,y+np.sin(a)*q,z+.08*s+h*.88*t+.1*s-q*.45],1))
    ball(x,y,(z+h*.36)/Z,.1*s,'fir',2.4,1);leaves(np.concatenate(P),.04*s**.5,'fir',.35)
def markt():
    pave(.02,.02,2.96,2.96,'slab',1.4);lathe(1.5,1.5,[(.24,1.4),(.24,7),(.27,7.5),(.27,8.6),(.2,8.6)],'stone',26);lathe(1.5,1.5,[(.2,7.4),(0,7.41)],'water',26);col(1.5,1.5,1.4,24,.045,'stone');ball(1.5,1.5,27,.07,'gold',1,2)
    def stand(x,y,w,d,a,b,ware):
        for u in(0,w):
            for v,h in((0,25),(d,18)):beam((x+u,y+v,1),(x+u,y+v,h),.016,'beam',6)
        n=8
        for i in range(n):
            x0=x-.05+(w+.1)*i/n;x1=x-.05+(w+.1)*(i+1)/n;quads([[(x0,y+d+.1,16.5),(x1,y+d+.1,16.5),(x1,y-.05,26),(x0,y-.05,26)],[(x0,y+d+.1,13),(x1,y+d+.1,13),(x1,y+d+.1,16.5),(x0,y+d+.1,16.5)]],a if i%2 else b)
        box(x+.03,y+d*.35,w-.06,d*.5,1,8,'wood')
        for i in range(16):
            u,v=x+.07+(w-.14)*(i%8)/7,y+d*(.45+.25*(i//8))
            if ware=='obst':ball(u,v,10,.032,['berry','yellow','leaf2'][i//3%3],1,1)
            if ware=='brot':ball(u,v,9.8,.036,'thatch',.6,1)
            if ware=='krug' and i%2:models.krug(u,v,.55,9)
            if ware=='tuch' and i%2:box(u-.05,v-.03,.1,.08,9,2+i%5,['red','teal','yellow','blue'][i//2%4])
            if ware=='fisch':ball(u,v,9.6,.02,'steel',1,1)
    stand(.2,.25,.95,.5,'red','linen','obst');stand(1.8,.25,.95,.5,'teal','linen','brot');stand(.2,1.15,.7,.5,'yellow','linen','krug');stand(2.05,1.2,.72,.5,'blue','linen','tuch');stand(.25,2.15,.9,.5,'teal','linen','fisch');stand(1.75,2.15,.95,.5,'red','linen','obst')
    crate(1.32,.3,.18);barrel(1.62,.4);sack(1.2,2.7);sack(1.32,2.75);crate(1.5,2.55,.16)
def schrein():
    pave(.1,.1,.8,.8,'gravel',1);box(.24,.24,.52,.52,1,5,'stone');box(.33,.3,.3,.26,6,16,'rock');gy(.28,.24,.4,.38,22,10,'thatch','wood',.07,4);ball(.48,.58,11,.06,'gold',1.5,2);ball(.36,.72,5,.03,'glow',1.6,2);ball(.62,.72,5,.03,'glow',1.6,2);bush(.16,.85,.07,'leaf',120,'flower');bush(.86,.2,.08,'leaf',140,'flower');beam((.85,.85,0),(.85,.85,30),.012,'beam');mesh([(.85,.84,29),(.97,.84,28),(.95,.84,12),(.85,.84,13)],[(0,1,2,3)],'red')
def kloster():
    pave(0,0,3,3,'grass',.6);box(.25,.3,2.4,.85,0,34,'stone');gx(.25,.3,2.4,.85,34,26,'slate','stone',.08,7)
    for i in range(6):spitz('l',.45+i*.36,1.15,11,.15,10)
    box(2.0,.2,.62,.62,0,78,'stone');spitz('l',2.2,.82,50,.2,12,'dark');spitz('r',2.62,.4,50,.2,12,'dark');hip(2.0,.2,.62,.62,78,34,'slate',.05,7);beam((2.31,.51,110),(2.31,.51,122),.014,'gold')
    box(.25,1.15,.7,1.55,0,24,'plaster');gy(.25,1.15,.7,1.55,24,17,'tile','plaster',.08);wins(.25,1.15,.7,1.55,9,2,5,.13,9,'glass','ashlar');box(.95,2.1,1.75,.6,0,22,'plaster');gx(.95,2.1,1.75,.6,22,15,'tile','plaster',.08);wins(.95,2.1,1.75,.6,8,6,2,.13,9,'glass','ashlar')
    for i in range(4):bush(1.25+i*.36,1.75,.09,'leaf2',130,'flower')
    lathe(1.75,1.45,[(.13,.6),(.13,6),(.09,6)],'stone',18);door('r',2.65,2.28,.24,14);tree(2.85,1.7,.45)
def goldmine():mine('go')
def muenze():
    box(.2,.2,1.45,1.25,0,5,'stone');box(.22,.22,1.41,1.21,5,25,'ashlar');wins(.22,.22,1.41,1.21,13,4,3,.14,10,'glass','iron');hip(.22,.22,1.41,1.21,30,20,'dtile',.1,6,.2);door('l',.8,1.43,.28,16,'iron','stone');chim(1.2,.4,38,22,.2)
    for i in range(5):lathe(.35+i*.1,1.68+.03*(i%2),[(.045,0),(.045,2+i%3*2),(0,2+i%3*2)],'gold',14)
    lathe(1.55,1.7,[(.13,0),(.15,5),(.13,5),(0,4)],'wood',18);ball(1.55,1.7,5,.11,'gold',.5,2);crate(1.72,1.2,.16)
def wald2(k):
    S=[[(.3,.3,1.1,'fir'),(.75,.42,1.2,'eiche'),(.32,.8,1.15,'fir')],[(.45,.32,1.25,'eiche'),(.2,.74,1.0,'eiche2'),(.78,.76,1.15,'eiche')],[(.66,.3,1.3,'fir'),(.28,.6,1.2,'eiche2'),(.8,.8,.9,'birke')],[(.28,.35,1.1,'fir'),(.7,.6,1.45,'fir'),(.25,.85,.8,'fir')],[(.5,.5,1.5,'eiche')],[(.3,.3,1.1,'birke'),(.72,.62,1.2,'fir'),(.25,.82,.9,'eiche2')],[(.35,.4,1.2,'birke'),(.72,.7,1.05,'birke')],[(.5,.45,1.6,'fir'),(.2,.8,.9,'fir'),(.85,.78,.8,'fir')]][k]
    for x,y,s,q in S:tree(x,y,s,'fir') if q=='fir' else laub(x,y,s*1.25,{'eiche':'leaf','eiche2':'l2','birke':'bi'}[q])
    for i in range(6):bush(R.random()*.9+.05,R.random()*.9+.05,.05+.05*R.random(),'leaf',110)
def laub(x,y,s,kind):
    mt={'leaf':'leaf','l2':'leaf2','bi':'birk'}[kind];h=.36*s;st='white' if kind=='bi' else 'bark';beam((x,y,0),(x+.02,y,h/Z*1.5),.042*s,st,r2=.022*s);P=[];n=13;w=.2 if kind=='bi' else .27
    for i in range(n):
        a=i*2.4+R.random()*.5;f=i/n;zz=h+.05*s+f*.48*s;q=w*s*math.sin(math.pi*min(.97,f*.8+.22))*(.75+.4*R.random());c=(x+math.cos(a)*q,y+math.sin(a)*q,zz);r=.125*s*(.8+.5*R.random());P.append(crown(c,r,int(420*s),.75));ball(c[0],c[1],c[2]/Z,r*.7,mt,.75,2)
        if i%3==0:beam((x,y,h/Z),(c[0],c[1],c[2]/Z),.012*s,st,5)
    leaves(np.concatenate(P),.021,mt,.65)
# ---- Menschen, Tiere, Wagen: Blick nach +x, Maße in Kacheln
def b3(a,b,r,m,r2=None,seg=8):return beam((a[0],a[1],a[2]/Z),(b[0],b[1],b[2]/Z),r,m,seg,r2)
def k3(x,y,z,r,m,sz=1,sub=2):return ball(x,y,z/Z,r,m,sz,sub)
def mensch(ph,top,hose,frau=False,hut=None,haar='dbeam',arm='geh',x0=0,sitz=False,korb=None,s=1):
    q=math.sin(ph);sw=.075*q
    if sitz:
        for y in(-.025,.025):b3((x0,y,.2),(x0+.08,y,.19),.02,hose);b3((x0+.08,y,.19),(x0+.09,y,.1),.017,hose)
        hz=.2
    else:
        hz=.185
        for y,d in((-.024,1),(.024,-1)):
            kn=(x0+sw*d*.55+.012,y,.1);fu=(x0+sw*d,y,.018+max(0,-math.cos(ph)*d)*.022);b3((x0,y,hz),kn,.021,hose);b3(kn,fu,.017,hose if hose!='skin' else 'skin');b3(fu,(fu[0]+.03,y,.012),.014,'dbeam')
    if frau:lathe(x0,0,[(.068,.045/Z),(.06,.1/Z),(.038,.2/Z),(.034,.23/Z)],top,16)
    lathe(x0,0,[(.036,(hz-.01)/Z),(.04,(hz+.04)/Z),(.047,(hz+.1)/Z),(.04,(hz+.13)/Z),(.014,(hz+.145)/Z)],top,14);b3((x0,0,hz+.13),(x0,0,hz+.17),.013,'skin');k3(x0+.004,0,hz+.195,.031,'skin',1.12);k3(x0-.007,0,hz+.204,.032,haar,1.05)
    if frau:k3(x0-.028,0,hz+.18,.02,haar,1.4)
    if hut=='stroh':lathe(x0,0,[(.065,(hz+.212)/Z),(.03,(hz+.222)/Z),(.026,(hz+.243)/Z),(0,(hz+.247)/Z)],'thatch',18)
    if hut=='zyl':lathe(x0,0,[(.047,(hz+.215)/Z),(.028,(hz+.217)/Z),(.028,(hz+.262)/Z),(0,(hz+.262)/Z)],'dark',18)
    if hut=='haube':k3(x0-.004,0,hz+.207,.036,'linen',1.0)
    if hut=='kappe':lathe(x0,0,[(.036,(hz+.21)/Z),(.034,(hz+.232)/Z),(0,(hz+.238)/Z)],'red',16)
    sc=hz+.115
    for y,d in((-.05,-1),(.05,1)):
        if arm=='geh' and not(korb and y>0):hd=(x0+sw*d*.8,y*1.15,sc-.105)
        elif arm=='schieb':hd=(x0+.1,y*1.05,sc-.075)
        elif arm=='zuegel':hd=(x0+.075,y*.6,sc-.06)
        else:hd=(x0+.03,y*1.2,sc-.09)
        el=((x0+hd[0])/2-.012,y*1.12,(sc+hd[2])/2);b3((x0,y*.9,sc),el,.015,top);b3(el,hd,.012,'skin' if arm!='zuegel' else top);k3(*hd,.013,'skin')
    if korb=='korb':lathe(x0+.035,.066,[(.02,.13/Z),(.036,.165/Z),(.03,.165/Z)],'thatch',12);k3(x0+.03,.066,.17,.022,'berry',.7,1);k3(x0+.05,.06,.17,.018,'yellow',.7,1)
    if korb=='sack':ball(x0-.055,0,(hz+.11)/Z,.06,'linen',1.25,2,.12,3)
def rad(x,y,r,m='wood',t=.016):
    n=16;p=[(x+math.cos(i/n*6.283)*r,y,r+math.sin(i/n*6.283)*r) for i in range(n+1)]
    for i in range(n):b3(p[i],p[i+1],t*.62,m,None,5)
    for i in range(0,n,2):b3(p[i],(x,y,r),t*.35,m,None,4)
    b3((x,y-.02,r),(x,y+.02,r),.018,'iron')
def ladung(x,y,z,l,b,art):
    if art==0:return
    for i in range(3):
        c=box(x+l*(i/3)+.01,y-b/2+.02,l/3-.02,b*.45,z/Z,(.09+.03*(i%2))/Z,'wood')
        ball(x+l*(i/3)+l/6,y+b*.22,(z+.045)/Z,.055,'linen',1,2,.15,i)
def karre(ph,voll):
    mensch(ph,'ochre','dbeam',hut='stroh',arm='schieb',x0=-.16);rad(.17,0,.055)
    for y in(-.055,.055):b3((-.06,y,.225),(.17,y*.4,.06),.011,'beam');b3((-.0,y,.14),(-.0,y,.0),.01,'beam')
    quads([[(-.02,.075,.135/Z),(.2,.055,.115/Z),(.22,.075,.2/Z),(-.05,.1,.2/Z)],[(.2,.055,.115/Z),(.2,-.055,.115/Z),(.22,-.075,.2/Z),(.22,.075,.2/Z)],[(.2,-.055,.115/Z),(-.02,-.075,.135/Z),(-.05,-.1,.2/Z),(.22,-.075,.2/Z)],[(-.02,-.075,.135/Z),(-.02,.075,.135/Z),(-.05,.1,.2/Z),(-.05,-.1,.2/Z)],[(-.02,-.075,.137/Z),(.2,-.055,.117/Z),(.2,.055,.117/Z),(-.02,.075,.137/Z)]],'wood')
    if voll:
        for i,(a,b,c) in enumerate(((.03,.03,.2),(.1,-.03,.2),(.16,.02,.19),(.08,.01,.25))):ball(a,b,c/Z,.055,'linen' if i%2 else 'thatch',.8,2,.15,i)
def pferd(ph,x,m='pf'):
    for d,(a,b) in enumerate(((.13,-.045),(.13,.045),(-.13,-.045),(-.13,.045))):
        o=math.sin(ph+(0,math.pi,math.pi*.8,math.pi*1.8)[d]);kn=(x+a+o*.04,b,.13);b3((x+a,b,.24),kn,.027,m,.019);b3(kn,(x+a+o*.075,b,.02+max(0,math.cos(ph+(0,math.pi,math.pi*.8,math.pi*1.8)[d]))*.03),.016,m);k3(x+a+o*.075,b,.018,.019,'dbeam',.8,1)
    o=ball(x,0,.275/Z,.085,m,1.05,3);o.scale=(1,1,1);k3(x+.12,0,.285,.082,m,1.1,3);k3(x-.11,0,.285,.087,m,1.05,3);b3((x-.1,0,.285),(x+.1,0,.28),.08,m,None,16);b3((x+.15,0,.31),(x+.245,0,.43),.055,m,.036,12);b3((x+.235,0,.44),(x+.325,0,.39),.036,m,.022,10);k3(x+.24,0,.44,.038,m)
    for y in(-.018,.018):b3((x+.225,y,.465),(x+.225,y*1.2,.5),.01,m,.003,5)
    for i in range(7):t=i/6;k3(x+.13+.095*t,0,.36+.11*t,.024,'dark',1.2,1)
    b3((x-.18,0,.32),(x-.24,0,.17),.02,'dark',.012)
def wagen(ph,voll):
    pferd(ph,.33);[b3((.42,y,.26),(-.06,y,.2),.011,'beam') for y in(-.1,.1)]
    for x in(-.12,-.5):
        for y in(-.15,.15):rad(x,y,.085)
    box(-.6,-.13,.58,.26,.13/Z,.03/Z,'wood')
    for y in(-.13,.115):box(-.6,y,.58,.018,.16/Z,.085/Z,'wood')
    box(-.6,-.13,.018,.26,.16/Z,.085/Z,'wood');box(-.1,-.11,.07,.22,.16/Z,.09/Z,'beam')
    old=set(bpy.context.scene.collection.objects);mensch(0,'teal','dbeam',hut='stroh',arm='zuegel',sitz=True,x0=0)
    for o in set(bpy.context.scene.collection.objects)-old:o.matrix_world=Matrix.Translation((-.07,0,.05))@o.matrix_world
    if voll:ladung(-.57,0,.165,.44,.2,1)
def lkw(ph,voll):
    for x in(.2,-.28,-.4):
        for y in(-.13,.13):b3((x,y-.02,.05),(x,y+.02,.05),.05,'dark',None,16);b3((x,y-.024,.05),(x,y+.024,.05),.024,'steel',None,12)
    box(-.5,-.12,.84,.24,.05/Z,.04/Z,'iron');box(.12,-.135,.21,.27,.08/Z,.22/Z,'teal');box(.2,-.125,.135,.25,.18/Z,.085/Z,'bglass');box(.14,-.138,.12,.276,.19/Z,.07/Z,'bglass');box(-.52,-.145,.62,.29,.09/Z,.27/Z,'panel');box(-.4,-.147,.36,.294,.16/Z,.12/Z,'teal');box(.325,-.12,.015,.05,.1/Z,.025/Z,'lit');box(.325,.07,.015,.05,.1/Z,.025/Z,'lit')
LOOK=[dict(m=('hide','skin',None),f=('hide','skin',None)),dict(m=('linen','skin',None),f=('red','skin',None)),dict(m=('ochre2','dbeam','stroh'),f=('blue','dbeam','haube')),dict(m=('dark2','dbeam','zyl'),f=('purp','dbeam','haube')),dict(m=('blue','dark2',None),f=('flower','dark2',None))]
FIG={}
for e in range(5):
    for g in'mf':
        for v in(0,1):
            l=LOOK[e][g];alt={'hide':'mud','linen':'teal','red':'yellow','ochre2':'grn','blue':'teal' if e==4 else 'red','dark2':'brn','purp':'grn','flower':'yellow'}[l[0]] if v else l[0]
            FIG[f'p{e}{g}{v}']=(26,24,lambda ph,l=l,alt=alt,g=g,v=v:mensch(ph,alt,l[1],g=='f',l[2] if not v or e==3 else None,['dbeam','thatch'][v],korb='korb' if g=='f' and v else None))
FIG['t0v']=(28,24,lambda ph:mensch(ph,'hide','skin',korb='sack'));FIG['t0l']=(26,24,lambda ph:mensch(ph,'hide','skin'))
FIG['t1v']=(36,30,lambda ph:karre(ph,1));FIG['t1l']=(36,30,lambda ph:karre(ph,0));FIG['t2v']=(66,50,lambda ph:wagen(ph,1));FIG['t2l']=(66,50,lambda ph:wagen(ph,0));FIG['t3v']=(60,46,lambda ph:lkw(ph,1))
def bogen(name,cw,ch,f,sc=3):
    fr=1 if name=='t3v' else 4;S=bpy.context.scene;W,Hh=cw*fr,ch*8;ay=ch*.36
    for d in range(8):
        for k in range(fr):
            old=set(S.collection.objects);f(k/4*2*math.pi);sx=(k+.5)*cw-W/2;sy=(d+.5)*ch+ay*.5-Hh/2;t=Vector((.70711,.70711,0))*(sx/45.2548)+Vector((.70711,-.70711,0))*(sy/22.6274);M=Matrix.Translation(t)@Matrix.Rotation(-d*math.pi/4,4,'Z')
            for o in set(S.collection.objects)-old:o.matrix_world=M@o.matrix_world
    me=bpy.data.meshes.new('g');q=40;me.from_pydata([(-q,q,0),(q,q,0),(q,-q,0),(-q,-q,0)],[],[(0,1,2,3)]);obj(me).is_shadow_catcher=True
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=W/45.2548;c.clip_end=400;o.location=Vector((.61237,-.61237,.5))*100;o.rotation_euler=(math.pi/3,0,math.pi/4)
    S.render.resolution_x=W*sc;S.render.resolution_y=Hh*sc;S.render.filepath=f'{OUT}/f_{name}.png';bpy.ops.render.render(write_still=True);json.dump({'fig':1,'cw':cw,'ch':ch,'ox':cw/2,'oy':ch/2+ay*.5,'fr':fr,'sc':sc},open(f'{OUT}/f_{name}.json','w'))
def mats2():
    m=mat;m('go','#6d5a3c','#d8a83a',bump=1,scale=9);m('birk','#5d7a2c','#a3b552',scale=3,bump=0,rough=.6);m('pf','#5a3a22','#7d5432',bump=.1,scale=4);m('ochre2','#8a6a3a','#a8854e',bump=.1);m('grn','#46603a','#5f7d4c',bump=.1);m('dark2','#26282e','#3a3d46',bump=.1);m('brn','#5a4030','#77583f',bump=.1);m('purp','#5b3a5e','#7a5180',bump=.1)
OLD=lib.mats
def neu():OLD();mats2()
lib.mats=neu
LISTE={}
for n,sz,s,H,sn in(('berg10a',10,3,5.6,.56),('berg10b',10,21,5.0,.66),('berg8a',8,8,4.7,.6),('berg8b',8,34,4.2,.68),('berg6a',6,12,3.3,.78),('berg6b',6,55,2.8,2)):LISTE[n+'_0']=(sz,int(H*39.2*.98)+30 if 0 else int(H*39.2*.9),berg,(sz,s,H,sn))
for n,sz,H in(('markt',3,50),('schrein',1,45),('kloster',3,125),('goldmine',2,70),('muenze',2,75)):LISTE[n+'_0']=(sz,H,globals()[n],())
for k in range(8):LISTE[f'wald{k}_0']=(1,85,wald2,(k,))
for k in(0,1):LISTE[f'fgold{k}_0']=(1,50,models.fels,(k,'go'))
if __name__=='__main__':
    want=sys.argv[1].split(',');lib.SAMPLES=int(sys.argv[2]) if len(sys.argv)>2 else 24
    for n in list(LISTE)+['f_'+k for k in FIG]:
        if want!=['all'] and not any(n.startswith(w) for w in want):continue
        if want==['all'] and os.path.exists(f'{OUT}/{n}.neu'):continue
        R.seed(n);reset()
        try:
            if n[:2]=='f_' :bogen(n[2:],*FIG[n[2:]])
            else:
                sz,H,f,a=LISTE[n];f(*a);shoot(n,sz,H,right=70+(sz>4)*70,below=24)
            open(f'{OUT}/{n}.neu','w');print('OK',n,flush=True)
        except Exception:
            import traceback;print('FEHLER',n,traceback.format_exc()[-700:],flush=True)
