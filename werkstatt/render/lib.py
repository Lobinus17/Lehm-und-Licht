import bpy,math,random,json,sys,os
import numpy as np
from mathutils import noise,Vector,Matrix
Z=1/39.19   # z-Angaben in Bildpunkten
R=random.Random(1)
MATS={}
def hexc(h,f=1):
    return tuple(min(1,((int(h[i:i+2],16)/255)**2.2)*f) for i in(1,3,5))+(1,)
def mat(name,c1,c2=None,rough=.85,kind=None,scale=6,bump=.25,mortar='#8a8074',bw=.12,bh=.05,metal=0,emit=0,stretch=(1,1,1),ms=.006,trans=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links
    p=next(n for n in N if n.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    co=N.new('ShaderNodeTexCoord');geo=co.outputs['Object']
    def nz(sc,det=6,src=geo,st=stretch):
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L.new(src,mp.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=.65;L.new(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
    def ramp(src,a,b,lo=.35,hi=.68):
        r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=lo;r.color_ramp.elements[1].position=hi;r.color_ramp.elements[0].color=a;r.color_ramp.elements[1].color=b;L.new(src,r.inputs[0]);return r.outputs[0]
    c2=c2 or c1;h=nz(scale*5);col=ramp(nz(scale),hexc(c1),hexc(c2))
    if kind in('brick','plank'):
        b=N.new('ShaderNodeTexBrick');mp=N.new('ShaderNodeMapping')
        L.new(co.outputs['UV'],mp.inputs['Vector']);
        if kind=='plank':mp.inputs['Rotation'].default_value=(0,0,math.pi/2)
        L.new(mp.outputs[0],b.inputs['Vector']);b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=bw;b.inputs['Row Height'].default_value=bh;b.inputs['Mortar Size'].default_value=ms;b.inputs['Mortar Smooth'].default_value=.3
        b.inputs['Color1'].default_value=hexc(c1);b.inputs['Color2'].default_value=hexc(c2);b.inputs['Mortar'].default_value=hexc(mortar)
        mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.7;L.new(b.outputs['Color'],mx.inputs[1]);L.new(ramp(nz(scale*.6),(.55,.52,.5,1),(1.15,1.12,1.08,1),.3,.7),mx.inputs[2]);col=mx.outputs[0]
        ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';L.new(b.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=-1.2;L.new(h,ad.inputs[2]);h=ad.outputs[0]
    # Schmutz und Verwitterung nach unten hin
    L.new(col,p.inputs['Base Color'])
    if bump:
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;L.new(h,bp.inputs['Height']);L.new(bp.outputs[0],p.inputs['Normal'])
    if emit:p.inputs['Emission Color'].default_value=hexc(c1);p.inputs['Emission Strength'].default_value=emit
    if trans:
        p.inputs['Subsurface Weight'].default_value=trans if 'Subsurface Weight' in p.inputs else 0
    MATS[name]=m;return m
def mats():
    MATS.clear();m=mat
    m('thatch','#8c6a33','#d9b469',scale=9,bump=.9,stretch=(9,9,1.2));m('thatch2','#7a5c30','#bf9a58',scale=9,bump=.9,stretch=(9,9,1.2))
    m('wood','#6a4526','#a3733f',kind='plank',bw=.9,bh=.055,mortar='#2a180d',bump=.5);m('dwood','#3f2817','#6b4527',kind='plank',bw=.9,bh=.05,mortar='#160c06',bump=.5);m('beam','#4a2f1c','#6e4a2c',bump=.4,stretch=(1,1,6));m('dbeam','#2f1d12','#4a3020',bump=.4);m('log','#5c3f27','#8a623d',bump=.8,scale=12);m('cut','#c79a62','#e3c08a',scale=20)
    m('plaster','#cdb48b','#ecdcb8',bump=.25,scale=4);m('white','#d9cfbb','#f3ecdc',bump=.2,scale=4);m('ochre','#c08a4c','#dcae70',bump=.25,scale=4);m('rose','#c98f6c','#e0b390',bump=.25,scale=4);m('mud','#7d5a38','#a88053',bump=.7,scale=8)
    m('marble','#d8d0c0','#f6f1e6',rough=.5,bump=.12,scale=3);m('slab','#a89c84','#cbbf a5'.replace(' ',''),kind='brick',bw=.25,bh=.25,mortar='#6f6552',bump=.35)
    m('stone','#7d766a','#a89f8f',kind='brick',bw=.17,bh=.085,mortar='#4e483f',bump=.7,ms=.008);m('ashlar','#a99f8c','#cfc5b0',kind='brick',bw=.2,bh=.1,mortar='#777061',bump=.4);m('dstone','#565049','#7b746a',kind='brick',bw=.17,bh=.085,mortar='#332f2a',bump=.7)
    m('brick','#8a3f29','#b05f40',kind='brick',bw=.075,bh=.028,mortar='#93806c',bump=.45,ms=.004);m('ybrick','#a97a4b','#c99a66',kind='brick',bw=.075,bh=.028,mortar='#97866f',bump=.4,ms=.004)
    m('tile','#9c4526','#cf7345',kind='brick',bw=.06,bh=.3,mortar='#4a1d10',bump=.9,ms=.007);m('dtile','#5f2b20','#8d4a35',kind='brick',bw=.06,bh=.3,mortar='#28100b',bump=.9,ms=.007);m('slate','#3d4549','#66716f',kind='brick',bw=.07,bh=.3,mortar='#1c2224',bump=.8,ms=.005);m('copper','#24594f','#46857a',rough=.55,bump=.2);m('shingle','#59432e','#8b6d4b',kind='brick',bw=.06,bh=.3,mortar='#20150c',bump=.9,ms=.006)
    m('dark','#0d0b0a','#1c1714',bump=0);m('glass','#22343b','#46626b',rough=.12,bump=0);m('bglass','#3d6f86','#76a9bd',rough=.06,bump=0,metal=.55,scale=1.4);m('lit','#ffc66a',emit=1.6,bump=0);m('glow','#ff5a10',emit=2.2,bump=0);m('cyan','#5ff5e0',emit=2.6,bump=0)
    m('iron','#33353a','#53565b',rough=.5,metal=.7,bump=.25);m('steel','#8b959a','#b6bfc2',rough=.35,metal=.8,bump=.08);m('rust','#6b3a22','#a5623a',rough=.8,metal=.3,bump=.4);m('concrete','#8f918d','#b4b5b0',bump=.2,scale=5);m('panel','#d3d8d8','#eef1f0',rough=.4,bump=.03);m('asphalt','#393b3e','#505255',bump=.4,scale=20)
    m('solar','#0e1e42','#1d3a72',rough=.15,kind='brick',bw=.11,bh=.11,mortar='#7d92b0',bump=0,ms=.004,metal=.3)
    m('soil','#4b3421','#76553a',bump=1,scale=9);m('clay','#7e4a2b','#b0714a',bump=.8,scale=6);m('gravel','#77716a','#a69f93',bump=1,scale=16);m('rock','#5f5b56','#a49d92',bump=1,scale=5);m('coal','#0f0f12','#34353b',rough=.35,bump=.9,scale=7);m('ore','#6a4a3a','#b06438',bump=1,scale=7);m('cu','#4d5f55','#3f9a83',bump=1,scale=6)
    m('leaf','#2c4a18','#5b8030',scale=3,bump=0,rough=.6);m('leaf2','#41601f','#83a03e',scale=3,bump=0,rough=.6);m('fir','#1a3520','#36583a',scale=4,bump=0,rough=.7);m('cyp','#1d3a1c','#3b5a2a',scale=4,bump=0);m('palm','#3d6122','#7d9a3b',scale=3,bump=0,rough=.5);m('vine','#4b6b22','#8aa23c',scale=5,bump=0);m('coffee','#17381b','#3d6a2e',scale=5,bump=0,rough=.4);m('grass','#4b6a28','#7f9a45',scale=8,bump=.6);m('bark','#3d2a1c','#66493310'[:7],bump=1,scale=14)
    m('wheat','#b98a35','#e6c06a',scale=5,bump=0);m('wool','#cfc6b4','#f0e9da',scale=14,bump=1);m('hide','#8d6238','#bd8c57',scale=6,bump=.4);m('red','#8d1f17','#b83a29',bump=.15);m('teal','#1c6f68','#2f978c',bump=.15);m('gold','#c08a22','#e8bd50',metal=.7,rough=.35,bump=0);m('yellow','#c99022','#e3b144',bump=.15);m('linen','#a8946a','#cdbb93',bump=.2);m('pot','#9a4f2e','#c27549',bump=.15);m('berry','#8d1430','#c23350',bump=0,rough=.4);m('water','#1d5c66','#3f8d92',rough=.05,bump=.1);m('skin','#c08c66');m('blue','#22466f','#3a6796',bump=.1);m('flower','#c0406a','#e58aa0',bump=0)
def obj(me):
    o=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(o);return o
def mesh(V,F,mt,uv=None,smooth=False):
    me=bpy.data.meshes.new('m');me.from_pydata([(x,-y,z*Z) for x,y,z in V],[],F)
    if uv:
        l=me.uv_layers.new();
        for i,u in enumerate(uv):l.data[i].uv=u
    me.materials.append(MATS[mt])
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update();return obj(me)
def ln(a,b):return math.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2+((a[2]-b[2])*Z)**2)
def quads(Q,mt,bev=0):
    V=[];F=[];U=[]
    for q in Q:
        i=len(V);V+=q;F.append(tuple(range(i,i+len(q))));u=ln(q[0],q[1]);v=ln(q[1],q[2]);k=q[0][0]+q[0][1]
        if len(q)==4:U+=[(k,q[0][2]*Z),(k+u,q[0][2]*Z),(k+u,q[0][2]*Z+v),(k,q[0][2]*Z+v)]
        else:U+=[(k,0),(k+u,0),(k+u/2,ln(q[2],[(q[0][j]+q[1][j])/2 for j in range(3)]))]
    return mesh(V,F,mt,U)
def box(x,y,w,d,z,h,mt,top=None,bev=.012):
    X=x+w;Y=y+d;H=z+h
    s=[[(x,Y,z),(X,Y,z),(X,Y,H),(x,Y,H)],[(X,Y,z),(X,y,z),(X,y,H),(X,Y,H)],[(X,y,z),(x,y,z),(x,y,H),(X,y,H)],[(x,y,z),(x,Y,z),(x,Y,H),(x,y,H)]];t=[[(x,Y,H),(X,Y,H),(X,y,H),(x,y,H)]]
    if top:quads(s,mt);return quads(t,top)
    return quads(s+t+[[(x,y,z),(X,y,z),(X,Y,z),(x,Y,z)]],mt)
def slope(a,b,c,d,mt,rows=7,th=1.6):
    "Dachfläche: Traufe a-b, First d-c, als überlappende Ziegelreihen"
    Q=[];mix=lambda p,q,t:tuple(p[i]+(q[i]-p[i])*t for i in range(3))
    for i in range(rows):
        lo,hi=i/rows,(i+1.15)/rows if i<rows-1 else 1;p,q,r,s=mix(a,d,lo),mix(b,c,lo),mix(b,c,hi),mix(a,d,hi);up=lambda p,k:(p[0],p[1],p[2]+k)
        p1,q1=up(p,th),up(q,th);Q+=[[p1,q1,r,s],[p,q,q1,p1]]
    quads(Q,mt);e=lambda p,k:(p[0],p[1],p[2]-k)
    quads([[e(a,2.2),e(b,2.2),e(c,2.2),e(d,2.2)],[e(a,2.2),e(b,2.2),(b[0],b[1],b[2]+th),(a[0],a[1],a[2]+th)],[e(b,2.2),e(c,2.2),c,b],[e(a,2.2),e(d,2.2),d,a]],'dbeam')
def gx(x,y,w,d,z,h,mt,wall,o=.09,rows=7):
    m=y+d/2;k=h*o/(d/2);r=z+h
    if wall:quads([[(x+w,y+d,z),(x+w,y,z),(x+w,m,r)],[(x,y,z),(x,y+d,z),(x,m,r)]],wall)
    slope((x-o,y+d+o,z-k),(x+w+o,y+d+o,z-k),(x+w+o,m,r),(x-o,m,r),mt,rows);slope((x+w+o,y-o,z-k),(x-o,y-o,z-k),(x-o,m,r),(x+w+o,m,r),mt,rows)
    beam((x-o,m,r+1),(x+w+o,m,r+1),.022,mt)
def gy(x,y,w,d,z,h,mt,wall,o=.09,rows=7):
    m=x+w/2;k=h*o/(w/2);r=z+h
    if wall:quads([[(x,y+d,z),(x+w,y+d,z),(m,y+d,r)],[(x+w,y,z),(x,y,z),(m,y,r)]],wall)
    slope((x+w+o,y+d+o,z-k),(x+w+o,y-o,z-k),(m,y-o,r),(m,y+d+o,r),mt,rows);slope((x-o,y-o,z-k),(x-o,y+d+o,z-k),(m,y+d+o,r),(m,y-o,r),mt,rows)
    beam((m,y-o,r+1),(m,y+d+o,r+1),.022,mt)
def hip(x,y,w,d,z,h,mt,o=.08,rows=6,flat=0):
    x-=o;y-=o;w+=2*o;d+=2*o;k=flat;i=min(w,d)/2*(1-k);a=[(x,y+d),(x+w,y+d),(x+w,y),(x,y)];b=[(x+i,y+d-i),(x+w-i,y+d-i),(x+w-i,y+i),(x+i,y+i)]
    for j in range(4):
        n=(j+1)%4;slope((*a[j],z),(*a[n],z),(*b[n],z+h),(*b[j],z+h),mt,rows)
    if k:quads([[(*p,z+h) for p in b]],mt)
def lathe(cx,cy,prof,mt,seg=28,z=0,smooth=True):
    V=[];F=[];U=[];n=len(prof)
    for r,h in prof:
        for j in range(seg):a=j/seg*2*math.pi;V.append((cx+math.cos(a)*r,cy+math.sin(a)*r,z+h))
    for i in range(n-1):
        for j in range(seg):
            k=(j+1)%seg;F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j));r=max(prof[i][0],prof[i+1][0])*2*math.pi;U+=[(j/seg*r,prof[i][1]*Z),((j+1)/seg*r,prof[i][1]*Z),((j+1)/seg*r,prof[i+1][1]*Z+abs(prof[i][0]-prof[i+1][0])),(j/seg*r,prof[i+1][1]*Z+abs(prof[i][0]-prof[i+1][0]))]
    o=mesh(V,F,mt,U,smooth);return o
def cyl(cx,cy,r,z,h,mt,top=None,r2=None,seg=28):
    r2=r if r2 is None else r2;lathe(cx,cy,[(r,z),(r2,z+h)],mt,seg);lathe(cx,cy,[(r2,z+h),(0,z+h+.01)],top or mt,seg,smooth=False)
def cone(cx,cy,r,z,h,mt,seg=32,rows=0):
    if rows:
        p=[]
        for i in range(rows):a=1-i/rows;p+=[(r*a,z+h*(1-a)),(r*a-.004,z+h*(1-a)+2.2)]
        lathe(cx,cy,p+[(0,z+h)],mt,seg)
    else:lathe(cx,cy,[(r,z),(0,z+h)],mt,seg)
def dome(cx,cy,r,z,mt,k=1,seg=32):lathe(cx,cy,[(r*math.cos(i/10*math.pi/2),z+math.sin(i/10*math.pi/2)*r/Z*k) for i in range(11)],mt,seg)
def beam(a,b,r,mt,seg=8,r2=None):
    A=Vector((a[0],-a[1],a[2]*Z));B=Vector((b[0],-b[1],b[2]*Z));d=B-A;L=d.length;q=d.to_track_quat('Z','Y').to_matrix();V=[];r2=r if r2 is None else r2
    for t,rr in((0,r),(L,r2)):
        for j in range(seg):w=j/seg*2*math.pi;V.append(A+q@Vector((math.cos(w)*rr,math.sin(w)*rr,t)))
    F=[(j,(j+1)%seg,seg+(j+1)%seg,seg+j) for j in range(seg)]+[tuple(range(seg-1,-1,-1)),tuple(range(seg,2*seg))]
    me=bpy.data.meshes.new('b');me.from_pydata(V,[],F);me.materials.append(MATS[mt]);
    for i in range(seg):me.polygons[i].use_smooth=True
    return obj(me)
def ball(x,y,z,r,mt,sz=1,sub=3,rough=0,seed=0):
    import bmesh
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1)
    for v in b.verts:
        k=1+rough*(noise.noise(v.co*1.3+Vector((seed,seed*2,0)))+.5*noise.noise(v.co*3+Vector((seed,0,7))));c=v.co*k;v.co=Vector((x+c.x*r,-y+c.y*r,z*Z+c.z*r*sz))
    me=bpy.data.meshes.new('k');b.to_mesh(me);b.free();me.materials.append(MATS[mt])
    if not rough:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return obj(me)
def rock(x,y,s,mt='rock',seed=None,sz=.8):return ball(x,y,s*4,s*.27,mt,sz,3,.75,R.random()*99 if seed is None else seed)
def leaves(P,size,mt,flat=.5):
    "viele kleine Blattflächen an Punkten P (eigene Koordinaten, z in Einheiten)"
    n=len(P);rng=np.random.default_rng(R.randrange(1<<30));a=rng.normal(size=(n,3));a/=np.linalg.norm(a,axis=1)[:,None];b=rng.normal(size=(n,3));b-=(a*b).sum(1)[:,None]*a;b/=np.linalg.norm(b,axis=1)[:,None];s=(size*(.6+.8*rng.random(n)))[:,None];Q=np.asarray(P)*[1,-1,1]
    V=np.stack([Q-a*s,Q+b*s*flat,Q+a*s,Q-b*s*flat],1).reshape(-1,3);me=bpy.data.meshes.new('l');me.vertices.add(4*n);me.vertices.foreach_set('co',V.ravel());me.loops.add(4*n);me.loops.foreach_set('vertex_index',np.arange(4*n));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(n)*4);me.materials.append(MATS[mt]);me.update();me.validate();return obj(me)
def crown(c,r,n,sz=1,seed=0):
    rng=np.random.default_rng(R.randrange(1<<30));a=rng.normal(size=(n,3));a/=np.linalg.norm(a,axis=1)[:,None];return np.array(c)+a*(r*(.75+.25*rng.random(n)**.5))[:,None]*[1,1,sz]
def tree(x,y,s=1,k='leaf'):
    if k=='fir':
        h=1.15*s;beam((x,y,0),(x,y,h/Z*.9),.035*s,'bark',r2=.01);P=[];rng=np.random.default_rng(R.randrange(1<<30))
        for i in range(11):
            t=i/11;rr=.33*s*(1-t)**.85+.02;m=int(420*(1-t)+60);a=rng.random(m)*6.283;q=rng.random(m)**.55*rr*(1+.18*np.sin(a*7+i));P.append(np.stack([x+np.cos(a)*q,y+np.sin(a)*q,.14*s+h*.88*t+.09*s-q*.45+rng.random(m)*.03],1))
        ball(x,y,h*.42/Z,.12*s,'fir',2.4,2);return leaves(np.concatenate(P),.026*s**.5,'fir',.3)
    if k=='cyp':
        h=1.2*s;beam((x,y,0),(x,y,h*.5/Z),.03,'bark');n=2600;rng=np.random.default_rng(R.randrange(1<<30));t=rng.random(n);a=rng.random(n)*6.283;q=.13*s*np.sin(np.pi*np.clip(t*.92+.05,0,1))**.7;ball(x,y,h*.52/Z,.095*s,'cyp',4.6,2);return leaves(np.stack([x+np.cos(a)*q,y+np.sin(a)*q,.06+h*t],1),.02,'cyp',.35)
    if k=='palm':
        h=.95*s;lx=(R.random()-.5)*.25;ly=(R.random()-.5)*.25;p=[(x+lx*t*t,y+ly*t*t,h*t/Z) for t in(0,.35,.7,1)]
        for i in range(3):beam(p[i],p[i+1],.034*s-.005*i,'bark')
        X,Y,H=p[3][0],p[3][1],h;P=[]
        V=[];F=[]
        for i in range(13):
            a=i*2.4;L=.42*s*(.85+.3*R.random());dr=.25+.5*R.random();pr=None
            for j in range(9):
                t=j/8;q=L*t;zz=H+.16*s*math.sin(t*2.2)*(1-dr*.4)-dr*.42*s*t*t;cx,cy=X+math.cos(a)*q,Y+math.sin(a)*q;w=.075*s*math.sin(math.pi*min(1,t*.85+.13));n=(-math.sin(a)*w,math.cos(a)*w);i0=len(V);V+=[(cx+n[0],cy+n[1],(zz-w*.55)/Z),(cx,cy,zz/Z),(cx-n[0],cy-n[1],(zz-w*.55)/Z)]
                if j:F+=[(i0-3,i0-2,i0+1,i0),(i0-2,i0-1,i0+2,i0+1)]
        return mesh(V,F,'palm')
    h=.42*s;beam((x,y,0),(x,y,h/Z*1.4),.05*s,'bark',r2=.03*s);m='leaf' if k=='leaf' else 'leaf2';P=[]
    for i in range(8):
        a=i*2.4+R.random();q=(.2 if i else 0)*s*(.6+.5*R.random());c=(x+math.cos(a)*q,y+math.sin(a)*q,h+.14*s+(.26*s*R.random() if i else .3*s));r=.185*s*(.8+.4*R.random());P.append(crown(c,r,int(620*s),.8));ball(c[0],c[1],c[2]/Z,r*.72,m,.8,2)
    return leaves(np.concatenate(P),.027,m,.6)
def bush(x,y,r,mt='leaf',n=500,fr=None):
    ball(x,y,r*.6/Z,r*.75,mt,.8,2);leaves(crown((x,y,r*.6),r,n,.8),.022,mt,.6)
    if fr:
        for p in crown((x,y,r*.62),r*1.02,26,.8):
            if p[2]>.03:ball(p[0],p[1],p[2]/Z,.014,fr,1,1)
def win(side,x,y,z,w,h,mt='glass',frame='beam',sill=True,cross=True):
    "Fenster auf der linken (l: y fest) oder rechten (r: x fest) Wand"
    f=.014;fz=f/Z
    if NACHT and mt in('glass','bglass','dark') and cross:mt='lit' if NR.random()<(.35 if mt=='dark' else .62) else mt
    B=(lambda a,b,c,d,p,q,m:box(x+a,y+c,b,d,z+p,q,m)) if side=='l' else (lambda a,b,c,d,p,q,m:box(x+c,y+a,d,b,z+p,q,m))
    B(0,w,-.02,.026,0,h,mt);B(-f,f,-.02,.045,-fz,h+2*fz,frame);B(w,f,-.02,.045,-fz,h+2*fz,frame);B(0,w,-.02,.045,h,fz,frame);B(-.02 if sill else 0,w+(.04 if sill else 0),-.02,.06 if sill else .045,-fz*1.3,fz*1.3,frame)
    if cross:B(w/2-.004,.008,-.02,.034,0,h,frame);B(0,w,-.02,.034,h*.55,.008/Z,frame)
def wins(x,y,w,d,z,n,m,ww,h,mt='glass',frame='white',lit=0,**k):
    for i in range(n):win('l',x+w*(i+.5)/n-ww/2,y+d,z,ww,h,'lit' if R.random()<lit else mt,frame,**k)
    for i in range(m):win('r',x+w,y+d*(i+.5)/m-ww/2,z,ww,h,'lit' if R.random()<lit else mt,frame,**k)
def door(side,x,y,w,h,mt='dwood',frame='beam',z=0):
    win(side,x,y,z,w,h,mt,frame,False,False)
def chim(x,y,z,h,w=.13,mt='brick'):
    box(x,y,w,w,z,h,mt);box(x-.015,y-.015,w+.03,w+.03,z+h-3,2.4,mt);box(x+.025,y+.025,w-.05,w-.05,z+h-1,1.6,'dark')
def barrel(x,y,z=0,s=1):
    lathe(x,y,[(.062*s,0),(.078*s,3.2*s),(.08*s,5*s),(.078*s,7*s),(.062*s,10*s),(0,10*s)],'wood',18,z)
    for h in(2,7.6):lathe(x,y,[(.0795*s,h*s),(.081*s,(h+.9)*s)],'iron',18,z)
def crate(x,y,s=.17,z=0,mt='wood'):
    h=s/Z*.85;box(x,y,s,s,z,h,mt);t=.018
    for a,b in((0,0),(s-t,0),(0,s-t),(s-t,s-t)):box(x+a-.004,y+b-.004,t+.008,t+.008,z,h+.4,'beam')
def sack(x,y,z=0,s=1):ball(x,y,z+4*s,.07*s,'linen',1.15,2,.12,R.random()*9)
def logs(x,y,l,n=4,ax='y',r=.045):
    k=n;row=0
    while k>0:
        for i in range(k):
            o=(i+row*.5)*r*2.05;z=(r+row*r*1.75)/Z;a,b=((x+o,y,z),(x+o,y+l,z)) if ax=='y' else ((x,y+o,z),(x+l,y+o,z));beam(a,b,r,'log',10);e=.002
            beam((b[0],b[1],b[2]),(b[0]+(e if ax=='x' else 0),b[1]+(e if ax=='y' else 0),b[2]),r*.86,'cut',10)
        k-=1;row+=1
def fence(x,y,w,d,h=9,mt='beam',gap=.2):
    for a,b,c,e in((x,y,x+w,y),(x,y,x,y+d),(x,y+d,x+w,y+d),(x+w,y,x+w,y+d)):
        n=max(1,round((abs(c-a)+abs(e-b))/gap))
        for z in(h*.45,h*.8):beam((a,b,z),(c,e,z+R.random()),.009,mt,6)
        for i in range(n+1):beam((a+(c-a)*i/n,b+(e-b)*i/n,0),(a+(c-a)*i/n,b+(e-b)*i/n,h+R.random()),.013,mt,6)
def flag(x,y,z,h,mt='red'):
    beam((x,y,z),(x,y,z+h),.01,'beam',6);V=[];F=[];n=9
    for i in range(n+1):t=i/n;o=math.sin(t*5)*.025*t;V+=[(x+t*.2,y-t*.2+o,z+h-t*1.5),(x+t*.2,y-t*.2+o,z+h-9+t*2)]
    for i in range(n):F.append((2*i,2*i+1,2*i+3,2*i+2))
    mesh(V,F,mt,None,True)
def crop(x,y,w,d,mt='wheat',h=.17,n=5200,rows=0,s=.012):
    rng=np.random.default_rng(R.randrange(1<<30));px=x+rng.random(n)*w;py=y+rng.random(n)*d
    if rows:py=y+(np.floor((py-y)/d*rows)+.5+(rng.random(n)-.5)*.55)/rows*d
    hh=h*(.75+.4*rng.random(n));a=rng.random(n)*6.283;lx=(rng.random((n,2))-.5)*.05;c,q=np.cos(a)*s*.5,np.sin(a)*s*.5
    V=np.stack([np.stack([px-c,-(py-q),0*hh],1),np.stack([px+c,-(py+q),0*hh],1),np.stack([px+c*1.6+lx[:,0],-(py+q*1.6+lx[:,1]),hh],1),np.stack([px-c*1.6+lx[:,0],-(py-q*1.6+lx[:,1]),hh],1)],1).reshape(-1,3)
    me=bpy.data.meshes.new('c');me.vertices.add(4*n);me.vertices.foreach_set('co',V.ravel());me.loops.add(4*n);me.loops.foreach_set('vertex_index',np.arange(4*n));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(n)*4);me.materials.append(MATS[mt]);me.update();me.validate();return obj(me)
def ground(x,y,w,d,mt='soil',h=1.2,rough=.03):
    "unregelmäßige flache Fläche"
    n=44;V=[(x+w/2,y+d/2,h)]
    for i in range(n):a=i/n*2*math.pi;c,s=math.cos(a),math.sin(a);k=1/max(abs(c),abs(s))**.82*(1+rough*noise.noise(Vector((c*2+x,s*2+y,w)))*2);V.append((x+w/2+c*w/2*k,y+d/2+s*d/2*k,h))
    for i in range(n):p=V[1+i];V.append((x+w/2+(p[0]-x-w/2)*1.05,y+d/2+(p[1]-y-d/2)*1.05,-1))
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)];return mesh(V,F,mt)
def pave(x,y,w,d,mt='slab',h=1.6):return box(x,y,w,d,0,h,mt)
def col(x,y,z,h,r=.05,mt='marble'):
    box(x-r*1.35,y-r*1.35,r*2.7,r*2.7,z,1.6,mt);lathe(x,y,[(r*1.1,1.6),(r,3),(r*.97,h*.5),(r*.85,h-3.4),(r*1.25,h-2)],mt,16,z);box(x-r*1.35,y-r*1.35,r*2.7,r*2.7,z+h-2,2,mt)
def sheep(x,y,a=0):
    c,s=math.cos(a),math.sin(a);ball(x,y,7,.075,'wool',.85,3,.25,x*9);ball(x+c*.05,y+s*.05,7.5,.06,'wool',.85,3,.25,x*7);ball(x+c*.115,y+s*.115,9,.03,'dbeam',1.1,2)
    for u,v in((.05,.03),(.05,-.03),(-.05,.03),(-.05,-.03)):beam((x+c*u-s*v,y+s*u+c*v,0),(x+c*u-s*v,y+s*u+c*v,5),.009,'dbeam',6)
def stairs(x,y,w,d,z,h,n,mt='marble'):
    for i in range(n):k=i*.055;box(x+k,y+k,w-2*k,d-2*k,z+h*i/n,h/n,mt)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);mats();s=bpy.context.scene
    s.render.engine='CYCLES';s.cycles.samples=SAMPLES;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.film_transparent=True;s.view_settings.view_transform='AgX'
    for l in('AgX - Medium High Contrast','AgX - Base Contrast'):
        try:s.view_settings.look=l;break
        except Exception:pass
    s.view_settings.exposure=.35;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');b.inputs[0].default_value=(.52,.68,1,1);b.inputs[1].default_value=.85
    l=bpy.data.lights.new('s','SUN');l.energy=4.6;l.color=(1,.9,.74);l.angle=.02;o=bpy.data.objects.new('s',l);s.collection.objects.link(o);o.rotation_euler=(-Vector((-.5,-.8,1.15))).to_track_quat('-Z','Y').to_euler()
SAMPLES=48
NACHT=False;NR=random.Random(3)
def shoot(name,n,H,right=70,below=24,rot=None,sc=2):
    s=bpy.context.scene
    if rot is not None:
        M=Matrix.Rotation(rot,4,'Z')
        for o in s.collection.objects:
            if o.type=='MESH':o.matrix_world=M@o.matrix_world
    dx=22 if n else 0;W=(n*64+right+26) if n else H*2;Hh=(n*32+H+below) if n else H*2
    me=bpy.data.meshes.new('g');k=n+4;me.from_pydata([(-3,3,0),(k,3,0),(k,-k,0),(-3,-k,0)],[],[(0,1,2,3)]);g=obj(me);g.is_shadow_catcher=not NACHT
    if NACHT:me.materials.append(MATS['grass'])
    zc=(H-n*32-below)/2+n*16 if n else H*.35;oy=zc+Hh/2-n*16
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=W/45.2548;c.clip_end=300
    k=dx/45.2548*.70711;t=Vector((n/2+k,-n/2+k,zc*Z));o.location=t+Vector((.61237,-.61237,.5))*60;o.rotation_euler=(math.pi/3,0,math.pi/4)
    s.render.resolution_x=int(W*sc);s.render.resolution_y=int(Hh*sc);f=f'{OUT}/{name}.png';s.render.filepath=f;bpy.ops.render.render(write_still=True)
    json.dump({'ox':W/2-dx,'oy':oy,'n':n},open(f'{OUT}/{name}.json','w'))
OUT=os.path.dirname(os.path.abspath(__file__))+'/out'

def nachtlicht():
    s=bpy.context.scene
    for o in list(s.collection.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND').inputs[1].default_value=0
    for k,v in(('lit',3.4),('glow',4),('cyan',3)):
        p=next(n for n in MATS[k].node_tree.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Emission Strength'].default_value=v
        if k=='lit':p.inputs['Emission Color'].default_value=(1,.55,.2,1)
    p=next(n for n in MATS['bglass'].node_tree.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Emission Color'].default_value=(.35,.55,.8,1);p.inputs['Emission Strength'].default_value=.05
