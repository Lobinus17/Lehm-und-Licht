# Naturnahes Aussehen: gealterte Oberflächen, gebrochene Kanten, echter Himmel, gewachsene Bäume.
# Legt sich über lib.py und alle Modelle, ohne deren Geometrie zu verändern
from lib import *
import lib,importlib
MOD={};MT={}
for k in('models','models2','models3','models4','models5','models6','models7','models8','models9','models10','models11','models12','models14'):
    MOD[k]=importlib.import_module(k);MT[k]=lib.mats
PFL={'leaf','leaf2','fir','cyp','palm','vine','coffee','birk','wheat','flower','berry','skin'}
LICHT={'lit','glow','cyan','water','dark','coal'}
WAND={'plaster','white','ochre','rose','mud','marble','stone','ashlar','dstone','brick','ybrick','concrete','wood','dwood','panel','terra','slab','shingle'}
KANTE={'wood','dwood','beam','dbeam','stone','ashlar','dstone','brick','concrete','iron','steel','rust','marble','plaster','rock','slate','tile','dtile','slab','log','terra','red','teal','blue','yellow'}
def lin(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in(1,3,5))+(1,)
def veredeln(name,m):
    t=m.node_tree;N=t.nodes;L=t.links;p=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
    if not p or name in LICHT:return
    bc=p.inputs['Base Color'];src=bc.links[0].from_socket if bc.links else None
    def mth(op,a,b=None,c=None,cl=False):
        n=N.new('ShaderNodeMath');n.operation=op;n.use_clamp=cl
        for i,v in enumerate((a,b,c)):
            if v is None:continue
            if isinstance(v,(int,float)):n.inputs[i].default_value=v
            else:L.new(v,n.inputs[i])
        return n.outputs[0]
    def mix(f,a,b,mode='MIX'):
        n=N.new('ShaderNodeMixRGB');n.blend_type=mode
        for i,v in enumerate((f,a,b)):
            if isinstance(v,(int,float,tuple)):n.inputs[i].default_value=v
            else:L.new(v,n.inputs[i])
        return n.outputs[0]
    co=N.new('ShaderNodeTexCoord').outputs['Object']
    def nz(sc,st=(1,1,1),det=4):
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L.new(co,mp.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;L.new(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
    ran=N.new('ShaderNodeObjectInfo').outputs['Random']
    if name in PFL:
        # Laub: Licht scheint durch, jedes Büschel hat einen eigenen Ton
        if name not in('skin','berry','flower') and src:
            v=mth('MULTIPLY_ADD',nz(23,det=1),1.5,.28);h=N.new('ShaderNodeHueSaturation');L.new(src,h.inputs['Color']);h.inputs['Saturation'].default_value=.96;L.new(mth('MULTIPLY_ADD',nz(6,det=1),.07,.462),h.inputs['Hue']);L.new(v,h.inputs['Value']);c=h.outputs[0];L.new(c,bc)
            out=next(n for n in N if n.type=='OUTPUT_MATERIAL');tr=N.new('ShaderNodeBsdfTranslucent');L.new(mix(1.0,c,(1.25,1.35,.55,1),'MULTIPLY'),tr.inputs[0]);x=N.new('ShaderNodeMixShader');x.inputs[0].default_value=.30;L.new(p.outputs[0],x.inputs[1]);L.new(tr.outputs[0],x.inputs[2]);L.new(x.outputs[0],out.inputs[0]);p.inputs['Roughness'].default_value=.55
        return
    if name in('glass','bglass','solar'):
        # Scheiben: spiegeln die Umgebung leicht verzogen
        if name!='solar':
            b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.10;b.inputs['Distance'].default_value=.05;L.new(nz(5,det=1),b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal']);p.inputs['Metallic'].default_value=.86 if name=='bglass' else .6;p.inputs['Roughness'].default_value=.05
            L.new(mix(mth('MULTIPLY_ADD',nz(9,det=0),2.2,-.6,True),lin('#39586a') if name=='bglass' else lin('#33464d'),lin('#8fb0bd') if name=='bglass' else lin('#7d959b')),bc)
        return
    if not src:
        r=N.new('ShaderNodeRGB');r.outputs[0].default_value=bc.default_value;src=r.outputs[0]
    for n in N:
        # jeder Ziegel, Stein und jedes Brett bekommt einen eigenen Ton
        if n.type=='TEX_BRICK':
            k=1.0 if name in('slab','ashlar','solar') else 1.6;A=[list(n.inputs[q].default_value) for q in('Color1','Color2')]
            n.inputs['Color1'].default_value=[A[0][i]*(1-.30*k) for i in range(3)]+[1];n.inputs['Color2'].default_value=[min(1,A[1][i]*(1+.13*k)) for i in range(3)]+[1]
    if name in('ore','cu'):src=mix(mth('MULTIPLY_ADD',nz(4.2,det=7),7.0,-3.35,True),mix(nz(6),lin('#5f5b56'),lin('#9d968b')),src)
    c=src;g=N.new('ShaderNodeNewGeometry')
    bev=N.new('ShaderNodeBevel');bev.samples=5;bev.inputs['Radius'].default_value=.014 if name in KANTE else .008
    nl=p.inputs['Normal'].links
    if nl:L.new(bev.outputs[0],nl[0].from_node.inputs['Normal'])
    else:L.new(bev.outputs[0],p.inputs['Normal'])
    c=mix(1.0,c,mix(mth('MULTIPLY_ADD',ran,.5,.25),(.80,.79,.77,1),(1.18,1.18,1.18,1)),'MULTIPLY')
    if name in WAND:
        s=mth('MULTIPLY',mth('MULTIPLY_ADD',nz(1,(15,15,1.0),6),4.6,-1.95,True),.62 if name not in('marble','panel','white') else .46);c=mix(s,c,mix(1.0,c,(.40,.35,.28,1),'MULTIPLY'))
        fl=mth('MULTIPLY_ADD',nz(2.3,det=9),5.5,-2.75,True);c=mix(mth('MULTIPLY',fl,.38),c,mix(1.0,c,(.62,.55,.45,1),'MULTIPLY'));z=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],z.inputs[0]);e=mth('MULTIPLY_ADD',z.outputs[2],-3.6,mth('MULTIPLY_ADD',nz(9),1.5,.22),True);c=mix(mth('MULTIPLY',e,.80),c,mix(.45,mix(1.0,c,(.40,.33,.25,1),'MULTIPLY'),(.055,.045,.028,1)))
    a=N.new('ShaderNodeAmbientOcclusion');a.samples=5;a.inputs['Distance'].default_value=.26;d=mth('MULTIPLY',mth('SUBTRACT',1.0,a.outputs['AO']),mth('MULTIPLY_ADD',nz(12),2.2,.35),True);c=mix(mth('MULTIPLY',d,.95),c,mix(1.0,c,(.34,.28,.22,1),'MULTIPLY'))
    if name in KANTE:
        q=N.new('ShaderNodeVectorMath');q.operation='DOT_PRODUCT';L.new(bev.outputs[0],q.inputs[0]);L.new(g.outputs['Normal'],q.inputs[1]);w=mth('MULTIPLY',mth('MULTIPLY_ADD',mth('ABSOLUTE',q.outputs['Value']),-9.0,8.8,True),mth('MULTIPLY_ADD',nz(14),2.4,-.75,True));c=mix(mth('MULTIPLY',w,.55),c,mix(1.0,c,(1.75,1.7,1.6,1),'MULTIPLY'))
    if name in('thatch','thatch2','shingle','tile','dtile','slate','wood'):
        # Dächer: Flechten und Regenspuren
        u=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],u.inputs[0]);f=mth('MULTIPLY',mth('MULTIPLY_ADD',nz(2.6,det=9),5.0,-2.35,True),mth('GREATER_THAN',u.outputs[2],.3));c=mix(mth('MULTIPLY',f,.60),c,mix(.40,mix(1.0,c,(.50,.52,.42,1),'MULTIPLY'),(.085,.095,.045,1)));hf=mth('MULTIPLY',mth('MULTIPLY_ADD',nz(1,(5,5,5),9),6.0,-3.4,True),.35);c=mix(hf,c,(.42,.39,.33,1))
    L.new(c,bc)
_S=lib.slope
def slope2(a,b,c,d,mt,rows=7,th=1.6):
    "Dach mit echten Ziegelgrößen statt weniger breiter Platten"
    if mt in('thatch','thatch2','copper','solar','glass','bglass','panel','steel','linen','grass','leaf','leaf2'):return _S(a,b,c,d,mt,rows,th)
    L=(ln(a,d)+ln(b,c))/2;n=max(rows,min(34,int(L/.052)));t0=.75;mx=lambda p,q,t:tuple(p[i]+(q[i]-p[i])*t for i in range(3));up=lambda p,k:(p[0],p[1],p[2]+k);V=[];F=[];U=[];g=random.Random(int(L*9999))
    for i in range(n):
        lo,hi=i/n,min(1,(i+1.25)/n);p,q,r_,s=mx(a,d,lo),mx(b,c,lo),mx(b,c,hi),mx(a,d,hi);k=t0*(1+.35*g.random());p1,q1=up(p,k),up(q,k);u0=g.random()*3+(i%2)*.03;w=ln(p,q);o=(ln(a,b)-w)/2;v=i*.301+.02
        for Q,h in(([p1,q1,r_,s],.06),([p,q,q1,p1],.01)):j=len(V);V+=Q;F.append((j,j+1,j+2,j+3));U+=[(u0+o,v),(u0+o+w,v),(u0+o+w,v+h),(u0+o,v+h)]
    mesh(V,F,mt,U);e=lambda p,k:(p[0],p[1],p[2]-k)
    return quads([[e(a,2.2),e(b,2.2),e(c,2.2),e(d,2.2)],[e(a,2.2),e(b,2.2),(b[0],b[1],b[2]+t0),(a[0],a[1],a[2]+t0)],[e(b,2.2),e(c,2.2),c,b],[e(a,2.2),e(d,2.2),d,a]],'dbeam')
lib.slope=slope2
for _m in MOD.values():
    if getattr(_m,'slope',None) is _S:_m.slope=slope2
def himmel():
    s=bpy.context.scene;w=s.world;N=w.node_tree.nodes;L=w.node_tree.links;b=next(n for n in N if n.type=='BACKGROUND');co=N.new('ShaderNodeTexCoord').outputs['Generated'];z=N.new('ShaderNodeSeparateXYZ');L.new(co,z.inputs[0])
    r=N.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=.0;E[0].color=(.045,.055,.035,1);E[1].position=1;E[1].color=(.13,.30,.72,1)
    for q,c in((.30,(.12,.13,.095,1)),(.47,(.30,.32,.29,1)),(.505,(1.0,.98,.92,1)),(.60,(.55,.74,1.0,1)),(.75,(.27,.50,.95,1))):e=E.new(q);e.color=c
    h=N.new('ShaderNodeMath');h.operation='MULTIPLY_ADD';L.new(z.outputs[2],h.inputs[0]);h.inputs[1].default_value=.5;h.inputs[2].default_value=.5;L.new(h.outputs[0],r.inputs[0])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=6;L.new(co,n.inputs['Vector']);q=N.new('ShaderNodeValToRGB');q.color_ramp.elements[0].position=.42;q.color_ramp.elements[1].position=.66;q.color_ramp.elements[0].color=(.72,.72,.72,1);q.color_ramp.elements[1].color=(1.9,1.85,1.75,1);L.new(n.outputs[0],q.inputs[0]);m=N.new('ShaderNodeMixRGB');m.blend_type='MULTIPLY';m.inputs[0].default_value=1;L.new(r.outputs[0],m.inputs[1]);L.new(q.outputs[0],m.inputs[2]);L.new(m.outputs[0],b.inputs[0]);b.inputs[1].default_value=.80
    for o in s.collection.objects:
        if o.type=='LIGHT':o.data.energy=5.4;o.data.angle=.022;o.data.color=(1,.905,.77)
    s.cycles.max_bounces=6;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03
# ---- Bäume
def _laub(P,size,mt,flat=.6):return leaves(P,size,mt,flat)
def baum(x,y,s,mt='leaf',form='rund',rinde='bark',seed=0,dicht=1.0):
    r=random.Random(seed);g=np.random.default_rng(seed);H={'rund':1.0,'hoch':1.18,'birke':1.15,'busch':.7}[form]*s;st=.30*s if form!='busch' else .12*s;lean=((r.random()-.5)*.10*s,(r.random()-.5)*.10*s)
    top=(x+lean[0],y+lean[1]);w={'rund':.37,'hoch':.27,'birke':.225,'busch':.34}[form]*s;dick={'birke':.019}.get(form,.032)*s
    beam((x,y,-1),(x+lean[0]*.5,y+lean[1]*.5,st*1.25/Z),dick*1.25,rinde,10,dick*.8);beam((x+lean[0]*.5,y+lean[1]*.5,st*1.2/Z),(*top,H*.80/Z),dick*.8,rinde,8,dick*.25)
    n={'rund':46,'hoch':42,'birke':36,'busch':30}[form];K=[];wu=[r.random()*6.28 for _ in range(4)]
    for i in range(n):
        f=(i+.5)/n;a=i*2.39996+r.random()*.9;pr=math.sin(math.pi*min(.985,.13+f*.86))**.72;pr*=1+.20*math.sin(a*2+wu[0])+.13*math.sin(a*3+wu[1]+f*4);d=w*pr*(.55+.5*r.random()**.6);zz=st*.92+f*(H-st*.92)+(r.random()-.5)*.07*s
        if form=='birke':zz-=.05*s*r.random()
        c=(x+lean[0]*f+math.cos(a)*d,y+lean[1]*f+math.sin(a)*d,zz);cr=s*(.062+.052*r.random())*(1.12 if form=='rund' else 1)
        K.append((c,cr))
        if i%4==0 and f<.8:beam((x+lean[0]*f*.7,y+lean[1]*f*.7,(st+f*(H-st)*.62)/Z),(c[0],c[1],c[2]/Z),dick*.30,rinde,5,dick*.08)
    P=[]
    for c,cr in K:
        m=int(300*dicht*(cr/(.09*s))**2*min(1.5,s**1.1));v=g.normal(size=(m,3));v/=np.linalg.norm(v,axis=1)[:,None];q=cr*g.random(m)**.42;v[:,2]=np.where(v[:,2]<-.35,v[:,2]*.35,v[:,2]);P.append(np.array(c)+v*q[:,None]*[1.28,1.28,.70])
        ball(c[0],c[1],c[2]/Z,cr*.52,mt,.6,1)
    return leaves(np.concatenate(P),.0155*s**.35,mt,.62)
def nadel(x,y,s,seed=0,art='fichte'):
    r=random.Random(seed);g=np.random.default_rng(seed);h=1.22*s;beam((x,y,-1),(x,y,h/Z*.97),.030*s,'bark',8,.004);P=[];n=15 if art=='fichte' else 9
    for i in range(n):
        t=(i+.3)/n;zz=h*(.13+.85*t) if art=='fichte' else h*(.52+.44*t);R0=(.31*s*(1-t)**.92+.012) if art=='fichte' else .25*s*math.sin(math.pi*(.22+.72*t));k=max(4,int(11*(1-t)+4));off=r.random()*6.28
        for j in range(k):
            a=off+j*6.283/k+(r.random()-.5)*.5;L=R0*(.78+.36*r.random());dr=(.42 if art=='fichte' else -.12)*L;m=int(95*L/(.25*s)*min(1.4,s))+14;u=g.random(m)**.72;b=(g.random(m)-.5)*(.36*L)*(1.05-u*.8);ca,sa=math.cos(a),math.sin(a);px=x+ca*u*L-sa*b;py=y+sa*u*L+ca*b;pz=zz-dr*u**1.5-np.abs(b)*.35+g.random(m)*.014*s+(.03*s*np.maximum(0,u-.75));P.append(np.stack([px,py,pz],1))
            if i<n-3 and j%2==0:beam((x,y,zz/Z),(x+ca*L*.7,y+sa*L*.7,(zz-dr*.55)/Z),.006*s,'bark',4,.002)
    if art=='fichte':ball(x,y,h*.40/Z,.075*s,'fir',3.2,2)
    return leaves(np.concatenate(P),.0175*s**.4,'fir',.26)
_T,_B,_L=lib.tree,lib.bush,MOD['models2'].laub
def statt(alt,neu):
    "alte Funktion verbraucht dieselben Zufallszahlen, ihre Körper werden durch neue ersetzt"
    def f(*a,**k):
        C=bpy.context.scene.collection.objects;da={o.name for o in C};alt(*a,**k)
        for o in [o for o in C if o.name not in da]:bpy.data.objects.remove(o)
        z=R.getstate();e=neu(*a,**k);R.setstate(z);return e
    return f
sd=lambda x,y,s:int(abs(x*7919+y*104729+s*1299709))%99991
def tree2(x,y,s=1,k='leaf'):
    if k=='fir':return nadel(x,y,s,sd(x,y,s))
    if k in('cyp','palm'):return _T(x,y,s,k)
    return baum(x,y,s*1.0,'leaf' if k=='leaf' else 'leaf2','rund',seed=sd(x,y,s))
def laub2(x,y,s,kind):
    q=sd(x,y,s);return baum(x,y,s*.92,'birk','birke','white',q,.85) if kind=='bi' else baum(x,y,s*.92,'leaf' if kind=='leaf' else 'leaf2','rund' if kind=='leaf' else 'hoch',seed=q)
def bush2(x,y,r,mt='leaf',n=500,fr=None):
    q=random.Random(sd(x,y,r));g=np.random.default_rng(sd(x,y,r));P=[]
    for i in range(9):
        a=i*2.4;d=r*.62*(i/8)**.6;c=(x+math.cos(a)*d,y+math.sin(a)*d,r*(.42+.45*q.random()*(1-i/12)));m=max(16,n//8);v=g.normal(size=(m,3));v/=np.linalg.norm(v,axis=1)[:,None];P.append(np.array(c)+v*(r*.44*g.random(m)**.4)[:,None]*[1.1,1.1,.85])
    ball(x,y,r*.42/Z,r*.55,mt,.75,2);P=np.concatenate(P);P[:,2]=np.maximum(P[:,2],.01);leaves(P,.0165,mt,.6)
    if fr:
        for p in P[g.integers(len(P),size=26)]:
            if p[2]>r*.4:ball(p[0],p[1],p[2]/Z+.4,.013,fr,1,1)
_K=lib.rock
def rock2(x,y,s,mt='rock',seed=None,sz=.8):
    "Fels mit Schichten, Kanten und Rissen statt weniger großer Flächen"
    import bmesh
    q=random.Random(sd(x,y,s));w=Vector((q.random()*50,q.random()*50,q.random()*50));b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=6 if s>.5 else 4,radius=1);E=[]
    for i in range(11):
        n=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(.25,.8))).normalized();E.append((n,.62+.34*q.random()))
    rr=s*.27;R3=Matrix.Rotation(q.random()*6.28,3,'Z')@Matrix.Rotation(.25,3,'X')
    for v in b.verts:
        c=v.co.normalized();k=1.12
        for n,d in E:
            t=c.dot(n)
            if t>.05:k=min(k,d/t)
        k*=1+.16*noise.noise(c*1.7+w)+.10*noise.ridged_multi_fractal(c*2.6+w,1,2.1,5,1,2)*.6-.05+.035*noise.noise(c*13+w)
        h=(R3@c).z*9;k*=1+.030*math.tanh(4*math.sin(h+2*noise.noise(c*2+w)));p=c*k;v.co=Vector((x+p.x*rr*1.05,-y+p.y*rr*1.05,s*4*Z+p.z*rr*sz))
    me=bpy.data.meshes.new('k');b.to_mesh(me);b.free();me.materials.append(MATS[mt]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return obj(me)
def einbauen():
    N={'tree':statt(_T,tree2),'bush':statt(_B,bush2),'laub':statt(_L,laub2),'rock':statt(_K,rock2)}
    for m in [lib,*MOD.values()]:
        for k,f in N.items():
            if getattr(m,k,None) in(_T,_B,_L,_K):setattr(m,k,f)
_R=lib.reset
def neuer_reset(modul):
    lib.mats=MT[modul];_R()
    for n,c1,c2 in(('leaf','#3a5a22','#7a9c42'),('leaf2','#4e6a28','#92aa4a'),('birk','#566a30','#8f9f50'),('fir','#1f412b','#4a704e'),('wheat','#a08038','#d3b768'),('grass','#4a5829','#737f45')):
        if n in MATS:
            q=next(k for k in MATS[n].node_tree.nodes if k.type=='VALTORGB');q.color_ramp.elements[0].color=lin(c1);q.color_ramp.elements[1].color=lin(c2)
    if modul=='models3':
        # Gräser: matter als Laub
        for n,c1,c2 in(('leaf','#43552b','#66783c'),('leaf2','#58642f','#80874a'),('birk','#6f6f3c','#9d9856')):
            q=next(k for k in MATS[n].node_tree.nodes if k.type=='VALTORGB');q.color_ramp.elements[0].color=lin(c1);q.color_ramp.elements[1].color=lin(c2)
    for n,m in list(MATS.items()):veredeln(n,m)
    if not lib.NACHT and 'lit' in MATS:
        # am Tag leuchtet kein Fenster
        q=next(k for k in MATS['lit'].node_tree.nodes if k.type=='BSDF_PRINCIPLED');q.inputs['Emission Strength'].default_value=0
        for l in list(q.inputs['Base Color'].links):MATS['lit'].node_tree.links.remove(l)
        q.inputs['Base Color'].default_value=lin('#5f7a86');q.inputs['Metallic'].default_value=.55;q.inputs['Roughness'].default_value=.12
    himmel()
einbauen()
