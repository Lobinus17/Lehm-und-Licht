# Menschen, Tiere, Karren, Autos und Soldaten in natürlichen Maßen. Blick nach +x, Maße in Kacheln, z in Kacheln
from lib import *
import lib,real
from models2 import b3,k3
pi=math.pi
# ---- Stoffe und Lacke
def stoffe():
    m=mat
    def st(n,a,b,**k):
        q=dict(rough=.92,bump=.55,scale=16);q.update(k);m(n,a,b,**q)
    for n,a,b in(('k_leinen','#a3977c','#c9bfa4'),('k_weiss','#c5bfb2','#e6e1d6'),('k_braun','#4a3626','#6b5038'),('k_dbraun','#2c2019','#45342a'),('k_ocker','#8a6a36','#a98a52'),('k_moos','#434730','#646849'),('k_blau','#2c3a4b','#4a5b6c'),('k_hblau','#6d8597','#93a8b5'),('k_rot','#6b271f','#8c3b2f'),('k_ziegel','#94533a','#b37253'),('k_pflaume','#43293f','#62405c'),('k_grau','#4d4d4d','#6e6d6a'),('k_schwarz','#141517','#26282b'),('k_jeans','#2a3648','#4a5a6e'),('k_beige','#9c8a6c','#bbaa8b'),('k_gelb','#b08a2c','#cba648'),('k_navy','#181d29','#2b3240'),('k_oliv','#454a30','#656a46'),('k_rosa','#a66a6a','#c18d88'),('k_petrol','#28565a','#437779')):st(n,a,b)
    m('holz','#64442a','#94704a',rough=.8,bump=.5,scale=9,stretch=(1,6,6));m('holz2','#4a3220','#6d5036',rough=.8,bump=.4,scale=9);st('k_fell','#4d3623','#86643f',bump=1,scale=26);st('k_dfell','#2f2118','#57402d',bump=1,scale=26);st('k_leder','#3a2517','#5c3e28',rough=.6,bump=.2);st('k_stroh','#a88a4e','#d2b878',bump=.9,scale=30);st('k_kette','#5b5f63','#93989b',rough=.4,metal=.8,bump=1,scale=60)
    for n,a,b in(('t0','#c08d6c','#d3a383'),('t1','#a5714f','#bd8967'),('t2','#7b4f34','#94664a'),('t3','#4c301f','#63422e')):m(n,a,b,rough=.6,bump=0,trans=.1)
    for n,a,b in(('r_braun','#2b1a10','#4b301d'),('r_schwarz','#0d0b0b','#1f1a19'),('r_grau','#77726b','#a19b92'),('r_blond','#8f6c33','#b8954f'),('r_rot','#5f2a13','#83431f')):m(n,a,b,rough=.65,bump=.5,scale=20)
    m('p_braun','#3d2414','#6a4427',rough=.6,bump=.15,scale=6);m('p_grau','#6e6a66','#96918b',rough=.6,bump=.15,scale=6);m('reifen','#0f0f10','#1d1d1f',rough=.85,bump=.2,scale=30);m('felge','#7d8286','#b4b9bc',rough=.35,metal=.8,bump=0);m('scheibe','#0c1216','#1c272d',rough=.06,bump=0);m('chrom','#a3a8ab','#cfd3d5',rough=.18,metal=.95,bump=0);m('blech','#6d7377','#9aa0a3',rough=.5,metal=.4,bump=.15);m('plane','#5d6454','#7d8471',rough=.8,bump=.4,scale=7);m('licht','#cfd2c8','#f1f1ea',rough=.1,bump=0);m('rueck','#5e0c0a','#8c1512',rough=.2,bump=0)
    for n,a in(('l_weiss','#bdbeba'),('l_silber','#8d9396'),('l_rot','#7b1613'),('l_blau','#1b3557'),('l_schwarz','#111214'),('l_gruen','#23402f'),('l_gelb','#c08d17'),('l_beige','#a9987a'),('l_orange','#b2521b')):
        q=m(n,a,rough=.42,bump=0);p=next(k for k in q.node_tree.nodes if k.type=='BSDF_PRINCIPLED')
        if 'Coat Weight' in p.inputs:p.inputs['Coat Weight'].default_value=.22;p.inputs['Coat Roughness'].default_value=.06
def anfang():
    real.neuer_reset('models12');stoffe()
# ---- Grundkörper
def netz(V,F,mt,glatt=True,mod=None):
    me=bpy.data.meshes.new('n');me.from_pydata([(x,-y,z) for x,y,z in V],[],F);me.materials.append(MATS[mt]);me.polygons.foreach_set('use_smooth',[glatt]*len(me.polygons));me.update();o=obj(me)
    import bmesh
    b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return o
def loft(R_,mt,a0=0,a1=2*pi,n=20,falten=0,fz=9,zu=True,dick=0):
    "Ringe (x,y,z,rx,ry[,Faltentiefe]) zu einer Haut verbunden; a0..a1 nur ein Ausschnitt, z. B. Umhang"
    rund=a1-a0>6.2;V=[];F=[];m=n if rund else n+1
    for r in R_:
        x,y,z,rx,ry=r[:5];f=r[5] if len(r)>5 else falten
        for j in range(m):
            a=a0+(a1-a0)*j/n;k=1+f*math.sin(a*fz+z*9)+.5*f*math.sin(a*(fz*1.7)+2);V.append((x+math.cos(a)*rx*k,y+math.sin(a)*ry*k,z))
    for i in range(len(R_)-1):
        for j in range(n if rund else n):
            k=(j+1)%m if rund else j+1;F.append((i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j))
    if zu and rund:F+=[tuple(range(m-1,-1,-1)),tuple(range((len(R_)-1)*m,len(R_)*m))]
    o=netz(V,F,mt)
    if not rund or dick:s=o.modifiers.new('d','SOLIDIFY');s.thickness=dick or .004
    return o
def rohr(P,r,mt,seg=10):
    "Schlauch durch Punkte mit Radien, weich an den Gelenken"
    for i in range(len(P)-1):b3(P[i],P[i+1],r[i],mt,r[i+1],seg)
    for p,q in zip(P,r):k3(*p,q*1.0,mt,1,2)
def quader(x,y,z,l,b,h,mt,r=.01,seg=3,oben=1,vorn=0):
    "Quader mit runden Kanten; oben: Verjüngung nach oben, vorn: Neigung der Front"
    u=b/2;w=u*oben;V=[(x,y-u,z),(x+l,y-u,z),(x+l,y+u,z),(x,y+u,z),(x+l*(1-oben)*.5,y-w,z+h),(x+l-vorn,y-w,z+h),(x+l-vorn,y+w,z+h),(x+l*(1-oben)*.5,y+w,z+h)]
    o=netz(V,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mt,True)
    if r:q=o.modifiers.new('b','BEVEL');q.width=r;q.segments=seg;q.limit_method='NONE';o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
# ---- Mensch
def mensch(ph,K,arm='geh',sitz=False,s=1,x0=0,z0=0):
    """K: haut, haar, frisur (kurz, lang, knoten, zopf, glatze), bart, ober, bein, schuh, lang (Saum über Boden), rock (Stoff), saumw,
    guertel, schuerze, umhang, hut, traeger, aermel (Stoff bis Hand oder None), kind"""
    alt=len(bpy.context.scene.collection.objects);g=K.get;H=g('haut','t0');L1,L2=.098,.092;S={};tief=0
    for d in(1,-1):
        f=ph+(0 if d>0 else pi)
        if sitz:a,k=1.45,1.35
        elif arm=='halt':a,k=(.10*d,.04)
        else:a,k=.40*math.sin(f),.07+.66*max(0,math.cos(f))
        kn=(L1*math.sin(a),-L1*math.cos(a));fu=(kn[0]+L2*math.sin(a-k),kn[1]-L2*math.cos(a-k));S[d]=(kn,fu,a-k);tief=min(tief,fu[1])
    hz=-tief+.014 if not sitz else .20
    st=g('bein','k_braun');sh=g('schuh','k_leder');nackt=g('nackt');lean=.012 if arm=='geh' else .03 if arm=='schieb' else 0
    for d in(1,-1):
        kn,fu,w=S[d];y=d*.0195;h=(0,y,hz);k=(kn[0],y,hz+kn[1]);f=(fu[0],y*1.05,hz+fu[1]);wm=st if not nackt else H
        rohr([h,k,f],[.0255,.0175,.0125 if nackt else .0145],wm);fx=.022*math.cos(w*.8);fz=.022*math.sin(w*.8)
        o=ball(0,0,0,.0135,sh,.80,2);o.scale=(1.75,.95,1);o.location=(f[0]+fx*.75,-f[1],f[2]+fz*.75-.004);o.rotation_euler=(0,-w*.7,0)
        if g('stiefel'):rohr([(k[0]*.45+f[0]*.55,f[1],k[2]*.45+f[2]*.55),f],[.0185,.0165],sh)
    ob=g('ober','k_leinen');sx=lean;sz=hz+.122
    loft([(0,0,hz-.022,.022,.031),(0,0,hz+.004,.0285,.0375),(sx*.3,0,hz+.040,.0245,.0315),(sx*.7,0,hz+.082,.0295,.0395),(sx,0,sz-.008,.0275,.0455),(sx,0,sz+.008,.020,.036),(sx,0,sz+.018,.011,.013)],ob,falten=.012)
    b3((sx,0,sz+.008),(sx+.006,0,sz+.040),.0115,H,.0105)
    spr=max(abs(S[1][1][0]),abs(S[-1][1][0]))
    if g('saum') is not None:
        zs=g('saum') if not sitz else hz-.02;w=g('weit',.052);fall=hz+.045-zs;t=min(1,fall/.2);v=max(.036,spr*t*1.02+(.018 if zs>.06 else .034))
        if sitz:loft([(0,0,hz+.04,.027,.034),(.05,0,hz+.028,.045,.042),(.085,0,hz-.02,.032,.045),(.095,0,hz-.085,.026,.045)],g('rock',ob),falten=.03)
        else:loft([(sx*.3,0,hz+.045,.0265,.0335,.01),(0,0,hz+.012,.034,.0415,.025),(0,0,(hz+zs)*.5,(v+.034)/2+.004,(w+.0415)/2,.06),(0,0,zs,v,w,.09)],g('rock',ob),n=36,dick=.003,zu=False)
    if g('guertel'):loft([(sx*.3,0,hz+.036,.0285,.0355),(sx*.35,0,hz+.049,.0280,.0350)],g('guertel'),zu=False,dick=.003)
    if g('schuerze'):
        zs=max(.03,(g('saum') or .08)+.02);v=max(.036,spr*1.02+(.018 if zs>.08 else .034));loft([(sx*.8,0,hz+.088,.0320,.030),(sx*.3,0,hz+.045,.0295,.0365),(0,0,hz+.0,.040,.045),(0,0,zs,v+.007,g('weit',.052)+.005)],g('schuerze'),-1.0,1.0,12,.02)
    if g('traeger'):
        for y in(-.018,.018):b3((sx+.028,y,sz-.012),(sx*.5+.026,y,hz+.05),.0045,g('traeger'),None,5);b3((sx-.024,y,sz-.004),(sx*.5-.022,y,hz+.05),.0045,g('traeger'),None,5)
        loft([(sx*.7,0,hz+.052,.030,.030),(sx*.7,0,hz+.088,.0325,.028)],g('traeger'),-.9,.9,8)
    if g('weste'):loft([(sx*.3,0,hz+.030,.0280,.0350),(sx*.7,0,hz+.080,.0320,.0415),(sx,0,sz-.004,.0290,.0440)],g('weste'),.35,2*pi-.35,22)
    # Arme
    am=g('aermel',ob);kurz=g('kurz')
    for d in(1,-1):
        y=d*.047;q=(sx,y,sz-.010);f=ph+(pi if d>0 else 0);U,V=.074,.068
        if arm=='geh' and not(g('korb') and d>0):a=.36*math.sin(f);e=a+.32+.12*math.sin(f);sp=.10
        elif arm=='schieb':a,e,sp=.35,.75,.05
        elif arm=='zuegel':a,e,sp=.35,1.25,-.12
        elif arm=='halt':a,e,sp=(.28,1.30,.05) if d>0 else(.25,1.05,.10)
        else:a,e,sp=.10,1.35,.0
        el=(q[0]+U*math.sin(a),q[1]+d*U*sp,q[2]-U*math.cos(a));ha=(el[0]+V*math.sin(e),el[1]-d*V*max(0,(.10 if arm=='geh' else .22)),el[2]-V*math.cos(e));rohr([q,el],[.0155,.0125],am);rohr([el,ha],[.0115,.0085],H if kurz else am);k3(*ha,.0105,H,1.15);HAND[d]=(ha[0]+x0,ha[1],ha[2]+z0)
    # Kopf
    kx=sx+.010;kz=sz+.058;o=ball(0,0,0,.0245,H,1.18,3);o.scale=(1.0,.86,1);o.location=(kx,0,kz);k3(kx+.0245,0,kz-.003,.0052,H,1.2,2);hr=g('haar','r_braun');fr=g('frisur','kurz')
    if fr!='glatze':
        o=ball(0,0,0,.0262,hr,1.12,3,.10,3);o.scale=(1,.90,1);o.location=(kx-.0052,0,kz+.0048)
        if fr=='lang':loft([(kx-.010,0,kz+.010,.022,.0245),(kx-.014,0,kz-.020,.020,.026),(kx-.017,0,kz-.052,.013,.024)],hr,.9,2*pi-.9,16,.05)
        if fr=='knoten':k3(kx-.029,0,kz+.010,.0125,hr)
        if fr=='zopf':rohr([(kx-.024,0,kz-.004),(kx-.034,.004,kz-.040),(kx-.030,.006,kz-.078)],[.0095,.0085,.004],hr,8)
    if g('bart'):o=ball(0,0,0,.0165,g('bart'),1.25 if g('bart')=='r_grau' else .95,3,.15,5);o.scale=(.85,.95,1);o.location=(kx+.0125,0,kz-.019)
    h=g('hut')
    if h=='stroh':loft([(kx-.002,0,kz+.010,.060,.056),(kx,0,kz+.015,.030,.027),(kx,0,kz+.034,.024,.022),(kx,0,kz+.038,.010,.010)],'k_stroh',falten=.02);loft([(kx,0,kz+.016,.0305,.0275),(kx,0,kz+.021,.0295,.0265)],'k_dbraun',zu=False)
    if h=='zyl':loft([(kx,0,kz+.013,.041,.036),(kx,0,kz+.016,.027,.0245),(kx,0,kz+.058,.029,.0265),(kx,0,kz+.0585,.004,.004)],'k_schwarz')
    if h in('kappe','muetze'):loft([(kx-.002,0,kz+.009,.029,.0265),(kx-.003,0,kz+.020,.034 if h=='muetze' else .027,.031 if h=='muetze' else .0245),(kx-.003,0,kz+.028,.018,.016),(kx-.003,0,kz+.030,.004,.004)],g('hutf','k_grau'));o=ball(0,0,0,.018,g('hutf','k_grau'),.22,2);o.location=(kx+.026,0,kz+.0125)
    if h=='haube':o=ball(0,0,0,.0288,g('hutf','k_weiss'),1.08,3,.05,2);o.scale=(1,.93,1);o.location=(kx-.0068,0,kz+.0055)
    if h=='gugel':o=ball(0,0,0,.0295,g('hutf','k_moos'),1.10,3);o.scale=(1,.93,1);o.location=(kx-.0070,0,kz+.0050);loft([(sx,0,sz-.022,.040,.057,.04),(sx,0,sz+.006,.030,.042),(kx-.006,0,kz-.024,.021,.022)],g('hutf','k_moos'),zu=False,dick=.003);rohr([(kx-.030,0,kz+.018),(kx-.046,0,kz-.004)],[.010,.003],g('hutf','k_moos'),8)
    if h=='damen':loft([(kx-.004,0,kz+.012,.046,.043),(kx-.004,0,kz+.017,.026,.024),(kx-.004,0,kz+.033,.022,.020),(kx-.004,0,kz+.035,.004,.004)],g('hutf','k_pflaume'),falten=.02);k3(kx+.010,.018,kz+.022,.0085,'k_rosa')
    if g('umhang'):zb=max(g('umzs',.07),.05);loft([(sx-.002,0,sz+.012,.021,.030),(sx-.004,0,sz-.004,.031,.052),(sx-.010,0,sz-.045,.037,.058,.04),(sx-.022-abs(spr)*.2,0,zb,.052,.068,.10)],g('umhang'),1.15,2*pi-1.15,30,.02,11)
    if g('schal'):loft([(sx+.002,0,sz-.030,.038,.056,.05),(sx+.002,0,sz-.006,.032,.050,.03),(sx+.004,0,sz+.014,.018,.020)],g('schal'),zu=False,dick=.004)
    if g('schaerpe'):rohr([(sx-.006,.040,sz+.004),(sx+.031,.012,sz-.035),(sx*.5+.030,-.022,hz+.045),(-.004,-.044,hz+.010)],[.009,.011,.012,.013],g('schaerpe'),8)
    if g('rucksack'):quader(sx-.066,0,hz+.040,.040,.054,.070,g('rucksack'),.012)
    if g('tasche'):x,y,z=HAND[-1];quader(x-x0-.024,y,z-z0-.044,.048,.013,.034,g('tasche'),.004)
    if g('korb'):x,y,z=HAND[1];x-=x0;z-=z0;loft([(x+.006,y+.006,z-.030,.024,.020),(x+.006,y+.006,z-.004,.034,.028),(x+.006,y+.006,z-.005,.028,.022),(x+.006,y+.006,z-.012,.022,.018)],'k_stroh',falten=.03);[k3(x+.006+a,y+.006+b,z-.004,.0105,m) for a,b,m in((-.012,0,'k_ziegel'),(.010,.007,'k_moos'),(.008,-.010,'k_ocker'))]
    if g('sack'):o=ball(0,0,0,.044,'k_leinen',1.35,3,.14,4);o.location=(sx-.050,0,sz-.022)
    if g('stab'):x,y,z=HAND[-1];rohr([(x-x0+.012,y,.0),(x-x0,y,z-z0),(x-x0-.004,y,z-z0+.10)],[.0045,.005,.0055],'k_leder',6)
    s*=g('gross',1);M=Matrix.Translation((x0,0,z0))@Matrix.Scale(s,4)
    for o in bpy.context.scene.collection.objects[alt:]:
        o.matrix_world=M@o.matrix_basis
HAND={}
P={
'p0m0':dict(ober='k_fell',saum=.105,guertel='k_leder',nackt=1,kurz=1,bart='r_braun',frisur='lang',haut='t1'),
'p0m1':dict(ober='k_leder',saum=.12,guertel='k_dbraun',nackt=1,kurz=1,umhang='k_dfell',umzs=.12,frisur='kurz',haar='r_schwarz',bart='r_schwarz',haut='t1'),
'p0m2':dict(ober='k_dfell',saum=.09,guertel='k_leder',nackt=1,kurz=1,bart='r_grau',haar='r_grau',frisur='lang',stab=1,haut='t1'),
'p0f0':dict(ober='k_leder',saum=.075,weit=.056,guertel='k_dbraun',nackt=1,kurz=1,frisur='zopf',haut='t1'),
'p0f1':dict(ober='k_fell',saum=.08,weit=.055,guertel='k_leder',nackt=1,kurz=1,frisur='lang',haar='r_rot',korb=1),
'p1m0':dict(ober='k_weiss',saum=.10,guertel='k_leder',nackt=1,kurz=1,haar='r_schwarz',haut='t1'),
'p1m1':dict(ober='k_weiss',saum=.035,weit=.058,nackt=1,schaerpe='k_rot',umhang='k_weiss',umzs=.05,haar='r_grau',haut='t0'),
'p1m2':dict(ober='k_ocker',saum=.10,guertel='k_leder',nackt=1,kurz=1,hut='stroh',haut='t2',bart='r_schwarz',haar='r_schwarz'),
'p1f0':dict(ober='k_ziegel',saum=.02,weit=.058,guertel='k_ocker',schal='k_leinen',frisur='knoten',nackt=1,haut='t1'),
'p1f1':dict(ober='k_hblau',saum=.02,weit=.057,guertel='k_weiss',kurz=1,frisur='knoten',haar='r_schwarz',nackt=1,korb=1,haut='t1'),
'p2m0':dict(ober='k_moos',saum=.12,guertel='k_leder',bein='k_dbraun',hut='gugel',hutf='k_braun',stiefel=1),
'p2m1':dict(ober='k_rot',saum=.115,guertel='k_leder',bein='k_grau',umhang='k_blau',umzs=.09,hut='kappe',hutf='k_rot',stiefel=1,bart='r_braun'),
'p2m2':dict(ober='k_leinen',saum=.13,guertel='k_dbraun',bein='k_braun',hut='stroh',haar='r_blond'),
'p2f0':dict(ober='k_blau',saum=.014,weit=.062,schuerze='k_weiss',hut='haube'),
'p2f1':dict(ober='k_rot',saum=.014,weit=.062,schal='k_leinen',hut='haube',hutf='k_leinen',korb=1),
'p3m0':dict(ober='k_schwarz',saum=.095,weit=.046,bein='k_grau',hut='zyl',bart='r_braun',schuh='k_schwarz',stab=1),
'p3m1':dict(ober='k_weiss',weste='k_braun',bein='k_dbraun',hut='muetze',hutf='k_grau'),
'p3m2':dict(ober='k_grau',traeger='k_blau',bein='k_blau',hut='muetze',hutf='k_dbraun',bart='r_schwarz',haar='r_schwarz',haut='t1'),
'p3f0':dict(ober='k_pflaume',saum=.012,weit=.070,schal='k_grau',hut='damen',frisur='knoten'),
'p3f1':dict(ober='k_grau',saum=.012,weit=.064,schuerze='k_leinen',frisur='knoten',haar='r_blond',korb=1),
'p4m0':dict(ober='k_petrol',bein='k_jeans',schuh='k_weiss',rucksack='k_schwarz',kurz=1,haut='t2',haar='r_schwarz'),
'p4m1':dict(ober='k_navy',bein='k_navy',schuh='k_schwarz',tasche='k_leder'),
'p4m2':dict(ober='k_weiss',bein='k_beige',schuh='k_grau',kurz=1,hut='kappe',hutf='k_rot',haar='r_blond'),
'p4f0':dict(ober='k_beige',saum=.10,weit=.047,guertel='k_dbraun',bein='k_schwarz',schuh='k_schwarz',frisur='lang',tasche='k_rot'),
'p4f1':dict(ober='k_ziegel',saum=.11,weit=.054,nackt=1,kurz=1,schuh='k_leder',frisur='zopf',haar='r_blond',korb=1)}
for e,o,q in((0,'k_fell',dict(nackt=1,kurz=1,saum=.10)),(1,'k_ocker',dict(nackt=1,kurz=1,saum=.10,guertel='k_leder')),(2,'k_ziegel',dict(saum=.13,bein='k_grau',guertel='k_leder')),(3,'k_grau',dict(bein='k_braun',hut='muetze',hutf='k_dbraun')),(4,'k_gelb',dict(bein='k_jeans',schuh='k_rot',rucksack='k_blau'))):P[f'p{e}k0']=dict(ober=o,gross=.70,haar='r_blond' if e%2 else 'r_braun',**q)
# ---- Karren und Tiere
def rad(x,y,r,speichen=8,mt='holz',t=.011,dreh=0):
    n=22;p=[(x+math.cos(i/n*2*pi)*r,y,r+math.sin(i/n*2*pi)*r) for i in range(n+1)]
    for i in range(n):b3(p[i],p[i+1],t,mt,None,6);q=lambda v:(x+(v[0]-x)*1.10,y,r+(v[2]-r)*1.10);b3(q(p[i]),q(p[i+1]),t*.42,'iron',None,5)
    for i in range(speichen):a=dreh+i/speichen*2*pi;b3((x+math.cos(a)*r*.96,y,r+math.sin(a)*r*.96),(x,y,r),t*.5,mt,t*.8,5)
    b3((x,y-.022,r),(x,y+.022,r),.017,mt,None,10);b3((x,y-.026,r),(x,y+.026,r),.007,'iron',None,8)
def karre(ph,voll):
    mensch(ph,P['p1m2'] if 0 else dict(ober='k_leinen',saum=.13,guertel='k_leder',bein='k_braun',hut='stroh',haut='t1'),arm='schieb',x0=-.17);rad(.18,0,.052,6,dreh=ph)
    for y in(-.050,.050):rohr([(-.075,y,.200),(.03,y*.9,.135),(.19,y*.35,.052)],[.0075,.009,.008],'holz',7);b3((.0,y*.9,.135),(-.012,y*1.05,.0),.0075,'holz',None,6)
    for i in range(5):
        y=-.044+i*.022;b3((-.015,y,.142),(.175,y*.8,.118),.0118,'holz',None,6)
    for y0,y1 in((.052,.078),(-.052,-.078)):
        for i in range(3):t=(i+.5)/3;b3((-.02,y0+(y1-y0)*t,.150+.070*t),(.19,(y0+(y1-y0)*t)*.85,.128+.070*t),.0118,'holz',None,6)
    for i in range(4):t=(i+.5)/4;b3((.185+.016*t,-.046-.018*t,.125+.075*t),(.185+.016*t,.046+.018*t,.125+.075*t),.0105,'holz',None,6)
    if voll:
        for i,(a,b,c) in enumerate(((.03,.024,.190),(.10,-.022,.190),(.150,.018,.175),(.085,.008,.232))):o=ball(0,0,0,.046,'k_leinen' if i%2 else 'k_beige',.82,3,.16,i);o.location=(a,-b,c);b3((a+.012,b,c+.034),(a+.018,b,c+.052),.010,'k_leinen',.015,7)
def pferd(ph,x,m='p_braun'):
    B=[(-.198,.262,.030,.034),(-.180,.270,.062,.058),(-.130,.276,.076,.070),(-.060,.268,.073,.070),(.020,.264,.074,.070),(.090,.274,.074,.062),(.135,.290,.062,.050),(.160,.300,.040,.036)];n=20;V=[];F=[]
    for a,z,rz,ry in B:
        for j in range(n):t=j/n*2*pi;V.append((x+a,math.cos(t)*ry,z+math.sin(t)*rz*(1.0 if math.sin(t)>0 else 1.06)))
    for i in range(len(B)-1):
        for j in range(n):k=(j+1)%n;F.append((i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j))
    netz(V,F+[tuple(range(n)),tuple(range((len(B)-1)*n,len(B)*n))],m)
    nk=.012*math.sin(ph*2);rohr([(x+.115,0,.300),(x+.175,0,.365+nk),(x+.215,0,.425+nk)],[.058,.040,.030],m,14);rohr([(x+.212,0,.432+nk),(x+.262,0,.400+nk),(x+.298,0,.372+nk)],[.030,.022,.0155],m,12)
    for y in(-.014,.014):b3((x+.204,y,.452+nk),(x+.203,y*1.5,.484+nk),.0085,m,.002,6)
    for i in range(12):t=i/11;ball(x+.112+.092*t,.006*math.sin(i*3),(.352+.100*t+nk)/Z,.020-.006*t,'r_schwarz',1.5,2,.3,i)
    rohr([(x+.214,0,.462+nk),(x+.236,.004,.436+nk)],[.010,.004],'r_schwarz',6);rohr([(x-.198,0,.285),(x-.228,0,.250),(x-.232,.004,.180),(x-.226,.004,.115)],[.014,.019,.021,.007],'r_schwarz',8)
    for a,b,fz in((.105,-.036,0),(.105,.036,pi),(-.142,-.036,pi*.75),(-.142,.036,pi*1.75)):
        f=ph+fz;hint=a<0;w=.30*math.sin(f);k=(.10+.75*max(0,math.cos(f)));q=(x+a,b,.240);kn=(q[0]+.105*math.sin(w+(.12 if hint else 0)),b,q[2]-.105*math.cos(w));w2=w-k*(.8 if hint else 1)
        fe=(kn[0]+.092*math.sin(w2),b,kn[2]-.092*math.cos(w2));hu=(fe[0]+.026*math.sin(w2+.4),b,fe[2]-.026*math.cos(w2+.4));rohr([q,kn,fe,hu],[.040 if hint else .031,.0165,.0115,.0125],m,9);k3(hu[0]+.004,b,max(.008,hu[2]-.004),.0155,'k_schwarz',.75)
    # Geschirr
    for i in range(16):
        t=i/16*2*pi;u=(i+1)/16*2*pi;f=lambda t:(x+.128+.026*math.sin(t),math.cos(t)*.057,.300+math.sin(t)*.066);b3(f(t),f(u),.0085,'k_leder',None,6)
    for i in range(16):
        t=i/16*2*pi;u=(i+1)/16*2*pi;f=lambda t:(x+.030,math.cos(t)*.0715,.264+math.sin(t)*.077);b3(f(t),f(u),.005,'k_dbraun',None,5)
    for y in(-.018,.018):rohr([(x+.285,y,.380+nk),(x+.17,y*2.6,.350),(x-.04,y*2.2,.345),(x-.28,y,.330)],[.003]*4,'k_dbraun',5)
def wagen(ph,voll,art=0):
    pferd(ph,.36,'p_grau' if art else 'p_braun')
    for y in(-.082,.082):rohr([(.50,y*.92,.285),(.20,y*1.05,.232),(-.10,y*1.1,.165)],[.0075,.0085,.010],'holz',7)
    for x in(-.14,-.53):
        for y in(-.148,.148):rad(x,y,.086 if x<-.3 else .072,10,dreh=ph*.6)
        b3((x,-.145,.082),(x,.145,.082),.012,'holz')
    for i in range(9):y=-.118+i*.0295;quader(-.635,y,.160,.590,.027,.014,'holz',.002,1)
    for y in(-.133,.133):
        for k in range(3):quader(-.638,y,.176+k*.033,.596,.012,.030,'holz',.002,1)
        for i in range(5):quader(-.625+i*.140,y*1.075,.150,.016,.012,.128,'holz2',.002,1)
    for x in(-.640,-.052):
        for k in range(3):quader(x,0,.176+k*.033,.012,.262,.030,'holz',.002,1)
    quader(-.150,0,.285,.075,.250,.014,'holz',.003,1);mensch(0,dict(ober='k_blau',saum=.1,bein='k_braun',weste='k_dbraun',hut='stroh',bart='r_grau',haut='t0'),arm='zuegel',sitz=True,x0=-.118,z0=.108)
    if voll:
        for i in range(3):
            x=-.600+i*.150;quader(x,-.055,.178,.125,.110,.085+.030*(i%2),'holz',.003,1)
            for k in(.018,.095):quader(x+k,-.055,.176,.014,.116,.090+.030*(i%2),'holz2',.002,1)
            o=ball(0,0,0,.058,'k_leinen' if i%2 else 'k_beige',.95,3,.14,i);o.location=(x+.066,-.062,.232);b3((x+.066,.062,.278),(x+.072,.062,.298),.012,'k_leinen',.017,7)
        for i in range(2):o=ball(0,0,0,.052,'k_beige',.9,3,.14,i+5);o.location=(-.520+i*.16,-.030,.300)
# ---- Fahrzeuge
def reifen(x,y,r,b=.040,zwil=False):
    s=1 if y>0 else -1
    for k in((0,-s*(b+.004)) if zwil else (0,)):
        c=lathe(0,0,[(r*.60,-b/2/Z),(r*.93,-b/2/Z),(r,-b*.30/Z),(r,b*.30/Z),(r*.93,b/2/Z),(r*.60,b/2/Z)],'reifen',30);c.matrix_world=Matrix.Translation((x,-(y+k),r))@Matrix.Rotation(pi/2,4,'X')
    c=lathe(0,0,[(0,b*.30/Z),(r*.20,b*.34/Z),(r*.24,b*.12/Z),(r*.52,b*.10/Z),(r*.60,b*.44/Z),(r*.64,b*.44/Z)],'felge',30);c.matrix_world=Matrix.Translation((x,-y,r))@Matrix.Rotation((pi/2)*s,4,'X')
    for i in range(5):a=i*1.2566;k=ball(0,0,0,r*.10,'reifen',1,1);k.location=(x+math.cos(a)*r*.38,-(y+s*b*.12),r+math.sin(a)*r*.38)
def profil(P_,b,mt,oben=1,r=.012,zt=None,seg=3):
    "Seitenansicht (x,z) auf Breite b gezogen; über der Höhe zt nach innen geneigt"
    n=len(P_);zm=max(p[1] for p in P_);z0=zt if zt is not None else min(p[1] for p in P_);w=lambda z:b/2*(1-(1-oben)*max(0,(z-z0))/max(1e-6,zm-z0));V=[(x,-w(z),z) for x,z in P_]+[(x,w(z),z) for x,z in P_]
    o=netz(V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mt);q=o.modifiers.new('b','BEVEL');q.width=r;q.segments=seg;q.angle_limit=.2;o.modifiers.new('w','WEIGHTED_NORMAL');return o
def pkw(lack,art=0):
    b=.232;L=.560;x=-L/2;k=0 if art==0 else .03
    if art==2:P1=[(x,.040),(x+L,.040),(x+L,.092),(x+L-.03,.118),(x+L-.15,.128),(x+.02,.134),(x,.110)];D_=[(x+.012,.128),(x+L-.175,.128),(x+L-.235,.196),(x+.05,.202)]
    else:P1=[(x,.040),(x+L,.040),(x+L,.088),(x+L-.025,.110),(x+L-.165,.126),(x+.10-k,.130),(x+.012,.124),(x,.100)];D_=[(x+.045-k,.126),(x+L-.175,.124),(x+L-.265,.186),(x+.145-k*2,.188)]
    profil(P1,b,lack,.95,.016,.09,4);profil(D_,b*.90,'scheibe',.80,.010,.126,3);zt=max(p[1] for p in D_);a0,a1=D_[3][0]+.006,D_[2][0]-.006;quader(a0,0,zt-.004,a1-a0,b*.725,.011,lack,.005)
    for u in(.0,.5,1.0):
        xm=a0+(a1-a0)*u;xb=D_[0][0]+.012+(D_[1][0]-.016-D_[0][0])*u if u!=.5 else xm-.006
        for s in(-1,1):b3((xb,s*b*.447,.128),(xm,s*b*.366,zt+.002),.0052,lack,None,6)
    for xr in(x+.100,x+L-.098):
        for s in(-1,1):c=lathe(0,0,[(.0,0),(.054,0),(.054,.5),(0,.5)],'k_schwarz',26);c.matrix_world=Matrix.Translation((xr,-s*b*.446,.046))@Matrix.Rotation(pi/2*s,4,'X');reifen(xr,s*b*.457,.045,.034)
    for s in(-1,1):
        quader(x+L-.020,s*.078,.084,.018,.044,.016,'licht',.004);quader(x-.002,s*.084,.096,.012,.038,.018,'rueck',.003);quader(x+L-.205,s*.128,.122,.016,.024,.014,lack,.004)
        for u in(.36,.60):quader(x+L*u,s*b*.492,.104,.024,.004,.004,'chrom',.001,1)
        b3((x+.16,s*b*.497,.074),(x+L-.16,s*b*.497,.074),.0022,'k_schwarz',None,4)
    quader(x+L-.010,0,.056,.012,.110,.020,'k_schwarz',.003);quader(x+L-.002,0,.064,.004,.050,.010,'l_weiss',.001,1);quader(x-.004,0,.070,.005,.050,.011,'l_weiss',.001,1);quader(x+.005,0,.034,L-.01,b*.90,.014,'k_schwarz',.004)
    if art==3:quader(a0+.05,0,zt+.006,.030,.070,.018,'l_gelb',.004)
def oldtimer(lack='l_schwarz',last=False):
    x=-.27;quader(x,0,.066,.56,.128,.016,'k_schwarz',.003)
    if last:
        for i in range(7):quader(x-.05,-.105+i*.035,.112,.330,.032,.012,'holz',.002,1)
        for y in(-.122,.122):
            for k in range(3):quader(x-.05,y,.126+k*.028,.330,.010,.025,'holz',.002,1)
            for i in range(4):quader(x-.045+i*.102,y*1.07,.110,.013,.009,.106,'k_schwarz',.001,1)
        for xx in(x-.054,x+.275):[quader(xx,0,.126+k*.028,.010,.244,.025,'holz',.002,1) for k in range(3)]
        for i in range(6):o=ball(0,0,0,.050,'k_leinen' if i%2 else 'k_beige',.85,3,.14,i);o.location=(x+.005+(i//2)*.105,-(-.055 if i%2 else .055),.172)
        profil([(.02,.075),(.150,.075),(.150,.215),(.135,.268),(.02,.272)],.205,lack,.94,.010,.17);profil([(.050,.165),(.1535,.165),(.142,.252),(.050,.252)],.2075,'scheibe',.95,.003,.17,1);quader(.005,0,.268,.160,.215,.012,lack,.005)
    else:
        profil([(x-.005,.080),(.06,.080),(.06,.150),(.055,.168),(x,.176),(x-.012,.140)],.196,lack,.96,.012);quader(x+.02,0,.262,.290,.200,.013,'k_schwarz',.006)
        for xx in(x+.030,x+.160,.030):
            for s in(-1,1):b3((xx,s*.090,.165),(xx,s*.092,.264),.0045,'k_schwarz',None,6)
        quader(.026,0,.170,.006,.178,.082,'scheibe',.002,1);quader(x+.05,0,.150,.055,.165,.050,'k_leder',.012);quader(x+.170,0,.140,.050,.165,.046,'k_leder',.012);quader(x+.012,0,.180,.010,.185,.080,'k_schwarz',.003)
    fx=.150 if last else .062;profil([(fx,.080),(fx+.150,.080),(fx+.150,.150),(fx+.140,.166),(fx,.180)],.118,lack,.86,.010,.12);quader(fx+.150,0,.082,.010,.100,.082,'chrom',.003);[quader(fx+.158,-.040+i*.0133,.086,.004,.004,.072,'k_schwarz',0) for i in range(7)]
    vx=fx+.112;hx=x+.075 if not last else x+.045
    for s in(-1,1):
        for xx,rr in((vx,.056),(hx,.056)):
            y=s*.106;c=lathe(0,0,[(.050,-.40),(.056,-.40),(.056,.40),(.050,.40)],'reifen',30);c.matrix_world=Matrix.Translation((xx,-y,rr))@Matrix.Rotation(pi/2,4,'X')
            for i in range(10):a=i*.6283;b3((xx+math.cos(a)*.050,y,rr+math.sin(a)*.050),(xx,y,rr),.0032,'l_beige' if not last else 'k_schwarz',.005,5)
            b3((xx,y-.012,rr),(xx,y+.012,rr),.011,'chrom')
            p=[(xx+math.cos(a)*.070,rr+math.sin(a)*.070) for a in(.25,.7,1.2,1.6,2.1,2.6,2.95)]
            for i in range(6):quads([[(p[i][0],y-.026,p[i][1]/Z),(p[i+1][0],y-.026,p[i+1][1]/Z),(p[i+1][0],y+.026,p[i+1][1]/Z),(p[i][0],y+.026,p[i][1]/Z)]],'k_schwarz')
        quader(hx+.065,s*.112,.060,vx-hx-.130,.040,.007,'k_schwarz',.002);k=ball(0,0,0,.018,'chrom',1,2);k.location=(fx+.150,-s*.070,.148);k=ball(0,0,0,.0145,'licht',1,2);k.location=(fx+.158,-s*.070,.148)
def lkw(art):
    fb={0:'l_weiss',1:'l_blau',2:'l_orange'}[art];x=-.50
    quader(x,0,.058,.86,.090,.028,'k_schwarz',.003)
    for xx,zw in((.225,False),(-.250,True),(-.355,True)):
        for s in(-1,1):reifen(xx,s*.112,.052,.036,zw)
    # Fahrerhaus
    profil([(.135,.066),(.350,.066),(.356,.150),(.330,.292),(.300,.306),(.135,.306)],.256,fb,.97,.016,.18,4);profil([(.300,.182),(.3555,.170),(.3375,.272),(.300,.280)],.236,'scheibe',.97,.005,.17,2);profil([(.200,.186),(.300,.178),(.300,.268),(.206,.272)],.2585,'scheibe',.965,.004,.18,1)
    quader(.340,0,.060,.024,.250,.046,'k_schwarz',.007);[quader(.350,0,.116+i*.013,.008,.150,.006,'k_schwarz',.001,1) for i in range(4)]
    for s in(-1,1):
        quader(.352,s*.094,.074,.014,.046,.022,'licht',.004);quader(.312,s*.146,.190,.012,.020,.054,'k_schwarz',.004);b3((.305,s*.126,.246),(.318,s*.146,.236),.003,'k_schwarz',None,5);quader(.195,s*.128,.080,.066,.010,.012,'k_schwarz',.002);quader(-.060,s*.118,.050,.190,.012,.040,'blech',.003);quader(x-.004,s*.105,.066,.008,.040,.016,'rueck',.002)
        for xx in(.225,-.302):quader(xx-.064 if xx>0 else xx-.115,s*.118,.110,.128 if xx>0 else .230,.040,.008,'k_schwarz',.003)
    if art<2:
        ko='l_weiss' if art==0 else 'l_silber';quader(x-.006,0,.092,.630,.272,.262,ko,.006);
        for s in(-1,1):
            for i in range(13):quader(x+.018+i*.049,s*.1362,.106,.003,.0022,.236,'blech',0)
            quader(x-.008,s*.1365,.092,.634,.0040,.014,'blech',.001,1);quader(x-.008,s*.1365,.342,.634,.0040,.012,'blech',.001,1)
            if art==0:quader(x+.115,s*.1380,.176,.385,.0024,.088,'l_blau',.001,1);quader(x+.150,s*.1394,.206,.300,.0020,.028,'l_weiss',.001,1)
        for k in(-.066,.066):quader(x-.012,k,.104,.006,.126,.236,ko,.003);b3((x-.016,k*.25,.112),(x-.016,k*.25,.330),.0036,'chrom',None,5)
        profil([(.150,.300),(.300,.306),(.190,.350),(.150,.352)],.215,fb,.92,.010,.31)
    else:
        for i in range(8):quader(x-.006,-.119+i*.034,.094,.630,.031,.012,'holz',.002,1)
        for s in(-1,1):
            for k in range(2):quader(x-.006,s*.133,.108+k*.036,.630,.009,.032,'blech',.003,1)
        quader(.116,0,.100,.012,.262,.150,'blech',.003);[b3((x+.01,-.092+i*.0465+(j%2)*.023,.130+j*.040),(.100,-.092+i*.0465+(j%2)*.023,.130+j*.040),.0228,'log',None,12) for j in range(3) for i in range(5-j)]
        [b3((x+.01-.002,-.092+i*.0465+(j%2)*.023,.130+j*.040),(x+.0085,-.092+i*.0465+(j%2)*.023,.130+j*.040),.0205,'cut',None,12) for j in range(3) for i in range(5-j)]
        for xx in(-.40,-.20,.02):[b3((xx,s*.128,.105),(xx,s*.128,.235),.0055,'k_schwarz',None,6) for s in(-1,1)];b3((xx,-.10,.248),(xx,.10,.248),.004,'l_orange',None,5)
def bus():
    x=-.44;profil([(x,.050),(x+.86,.050),(x+.872,.140),(x+.850,.298),(x+.82,.310),(x+.01,.310),(x,.290)],.262,'l_weiss',.95,.016,.20,4);profil([(x+.03,.160),(x+.8755,.150),(x+.8575,.276),(x+.03,.276)],.2655,'scheibe',.965,.004,.15,1);quader(x+.002,0,.072,.862,.2650,.052,'l_rot',.006)
    for i in range(7):[quader(x+.075+i*.112,s*.1318,.156,.009,.006,.124,'k_schwarz',.001,1) for s in(-1,1)]
    for xx in(-.265,.270):[reifen(xx,s*.116,.050,.034) for s in(-1,1)]
    quader(-.25,0,.306,.170,.150,.022,'l_silber',.008);quader(.10,0,.306,.110,.120,.018,'l_silber',.008)
    for s in(-1,1):quader(x+.862,s*.096,.080,.012,.044,.020,'licht',.004);quader(x-.004,s*.110,.090,.008,.028,.046,'rueck',.002)
# ---- Soldaten
def helm(kx,kz,mt,art):
    if art=='rom':o=ball(0,0,0,.0295,mt,1.05,3);o.location=(kx-.002,0,kz+.008);loft([(kx-.012,0,kz-.004,.032,.034),(kx-.016,0,kz-.010,.038,.040)],mt,1.2,2*pi-1.2,14);[b3((kx-.030+i*.006,0,kz+.036-.0011*(i-4)**2),(kx-.030+i*.006,0,kz+.062-.0013*(i-4)**2),.0055,'k_rot',.0065,6) for i in range(10)]
    if art=='eisen':loft([(kx,0,kz+.006,.047,.044),(kx,0,kz+.012,.031,.028),(kx,0,kz+.030,.023,.021),(kx,0,kz+.038,.004,.004)],mt)
    if art=='tschako':loft([(kx-.002,0,kz+.010,.0285,.0255),(kx-.004,0,kz+.058,.033,.030),(kx-.004,0,kz+.059,.004,.004)],'k_schwarz');o=ball(0,0,0,.018,'k_schwarz',.20,2);o.location=(kx+.026,0,kz+.012);k3(kx+.029,0,kz+.036,.0085,'gold');rohr([(kx+.020,0,kz+.058),(kx+.020,0,kz+.080)],[.006,.0075],'k_weiss',7)
    if art=='modern':o=ball(0,0,0,.0320,mt,.98,3);o.location=(kx-.004,0,kz+.007);loft([(kx-.003,0,kz+.0,.0325,.0300),(kx-.003,0,kz+.006,.0335,.0310)],mt)
    if art=='tuch':o=ball(0,0,0,.0283,'k_rot',1.0,3);o.scale=(1,.93,1);o.location=(kx-.005,0,kz+.009);rohr([(kx-.030,0,kz+.004),(kx-.044,.006,kz-.012),(kx-.046,.010,kz-.030)],[.008,.007,.002],'k_rot',6)
    if art=='spitz':loft([(kx-.002,0,kz-.004,.031,.029),(kx-.002,0,kz+.012,.030,.028),(kx-.002,0,kz+.036,.014,.013),(kx-.002,0,kz+.062,.002,.002)],mt)
def schild(x,y,z,b,h,mt,rand,rund=False):
    if rund:
        o=lathe(0,0,[(0,.55),(b*.5,.42),(b,.05),(b,-.05),(0,.2)],mt,26);o.matrix_world=Matrix.Translation((x,-y,z))@Matrix.Rotation(1.35,4,'Y')@Matrix.Rotation(.0,4,'X');k3(x+.018,y,z,.012,rand)
        for i in range(24):a=i/24*2*pi;c=(i+1)/24*2*pi;f=lambda a:(x-math.cos(a)*b*.22*0+.002,y+math.cos(a)*b,z+math.sin(a)*b);b3(f(a),f(c),.0038,rand,None,5)
    else:
        V=[];F=[];n=10
        for zz in(z-h,z+h):
            for i in range(n+1):t=(i/n-.5)*2;V.append((x+.022*(1-t*t),y+t*b,zz))
        for i in range(n):F.append((i,i+1,n+2+i,n+1+i))
        o=netz(V,F,mt);s=o.modifiers.new('d','SOLIDIFY');s.thickness=.006;k3(x+.028,y,z,.011,rand);b3((x+.0245,y,z-h*.85),(x+.0245,y,z+h*.85),.0030,rand,None,5);b3((x+.012,y-b*.8,z),(x+.024,y,z),.0030,rand,None,5);b3((x+.012,y+b*.8,z),(x+.024,y,z),.0030,rand,None,5)
def soldat(ph,e):
    lauf='waffe';K=[dict(ober='k_leinen',bein='k_dbraun',weste='k_blau',guertel='k_rot',stiefel=1,haut='t1',haar='r_schwarz',bart='r_schwarz',frisur='lang'),
        dict(ober='k_rot',saum=.115,nackt=1,kurz=1,guertel='k_leder',haut='t1'),dict(ober='k_kette',saum=.13,bein='k_dbraun',rock='k_blau',aermel='k_kette',guertel='k_leder',stiefel=1),
        dict(ober='k_navy',saum=.125,weit=.044,bein='k_weiss',stiefel=1,schuh='k_schwarz',guertel='k_weiss',rucksack='k_leder'),dict(ober='k_oliv',bein='k_oliv',stiefel=1,schuh='k_schwarz',guertel='k_dbraun',rucksack='k_moos',haut='t0'),
        dict(ober='k_petrol',saum=.09,bein='k_leinen',guertel='k_ocker',umhang='k_leinen',umzs=.11,haut='t2',haar='r_schwarz',bart='r_schwarz')][e]
    alt=[mensch(ph,K,arm=lauf)];hz=min(1,1)*.0
    # Höhe des Kopfs wie in mensch()
    t=0
    for d in(1,-1):
        f=ph+(0 if d>0 else pi);a,k=.40*math.sin(f),.07+.66*max(0,math.cos(f));t=min(t,-.098*math.cos(a)-.092*math.cos(a-k))
    hz=-t+.014;kx=.010;kz=hz+.122+.058;R_=HAND[1];L_=HAND[-1]
    helm(kx,kz,['k_rot','steel','steel','k_schwarz','k_oliv','copper'][e],['tuch','rom','eisen','tschako','modern','spitz'][e])
    if e==0:rohr([R_,(R_[0]+.05,R_[1]+.004,R_[2]+.055),(R_[0]+.075,R_[1]+.004,R_[2]+.120)],[.0055,.0065,.002],'steel',6);k3(*R_,.012,'gold')
    if e==1:
        for i in range(4):loft([(0,0,hz+.046+i*.019,.0315+.001*i,.0405+.001*i),(0,0,hz+.063+i*.019,.0325+.001*i,.0420+.001*i)],'steel',zu=False,dick=.003)
        for d in(1,-1):o=ball(0,0,0,.020,'steel',.8,2);o.location=(0,-d*.047,hz+.116)
        b3((R_[0],R_[1],.02),(R_[0]+.012,R_[1],.40),.0042,'holz',None,6);b3((R_[0]+.012,R_[1],.40),(R_[0]+.014,R_[1],.47),.003,'iron',.0012,5);schild(L_[0]+.012,-.052,hz+.035,.050,.082,'k_rot','gold')
    if e==2:rohr([(R_[0]-.02,R_[1],R_[2]-.02),R_,(R_[0]+.075,R_[1]+.004,R_[2]+.135)],[.007,.0048,.002],'steel',6);b3((R_[0]+.008,R_[1]-.022,R_[2]+.014),(R_[0]+.008,R_[1]+.022,R_[2]+.014),.004,'gold');schild(L_[0]+.012,-.052,hz+.050,.044,.066,'k_blau','k_weiss')
    if e==3:rohr([(R_[0]-.05,R_[1]-.004,R_[2]-.02),(R_[0]+.02,R_[1]-.008,R_[2]+.045),(R_[0]+.075,R_[1]-.014,R_[2]+.130)],[.011,.0070,.0055],'holz',7);b3((R_[0]+.02,R_[1]-.008,R_[2]+.052),(R_[0]+.110,R_[1]-.018,R_[2]+.195),.0036,'iron',None,6);b3((R_[0]+.110,R_[1]-.018,R_[2]+.195),(R_[0]+.130,R_[1]-.021,R_[2]+.232),.0024,'steel',.0008,5);[rohr([(.0,s*.036,hz+.128),(.032,0,hz+.090),(.030,-s*.034,hz+.048)],[.0045]*3,'k_weiss',6) for s in(1,-1)]
    if e==4:rohr([(R_[0]-.055,R_[1]-.012,R_[2]+.012),(R_[0]+.0,R_[1]-.016,R_[2]+.010),(R_[0]+.060,R_[1]-.022,R_[2]+.016)],[.0105,.0095,.006],'k_schwarz',7);b3((R_[0]+.060,R_[1]-.022,R_[2]+.016),(R_[0]+.105,R_[1]-.026,R_[2]+.019),.0036,'k_schwarz');b3((R_[0]+.022,R_[1]-.018,R_[2]+.010),(R_[0]+.030,R_[1]-.018,R_[2]-.024),.0065,'k_schwarz');loft([(0,0,hz+.046,.0335,.0420),(0,0,hz+.105,.0360,.0450)],'k_moos',zu=False,dick=.006);[quader(.030,y,hz+.048,.016,.018,.026,'k_moos',.004) for y in(-.024,.0,.024)]
    if e==5:b3((R_[0],R_[1],.02),(R_[0]+.014,R_[1],.46),.0045,'holz',None,6);b3((R_[0]+.014,R_[1],.455),(R_[0]+.016,R_[1],.515),.0095,'steel',.001,5);schild(L_[0]+.014,-.050,hz+.045,.058,0,'k_petrol','gold',True)
# ---- Bogen: 8 Blickrichtungen mal n Schritte
FIG={k:(28,25,8,6,lambda ph,k=k:mensch(ph,P[k])) for k in P}
FIG['t0v']=(30,25,9,6,lambda ph:mensch(ph,dict(P['p0m0'],sack=1)));FIG['t0l']=(28,25,8,6,lambda ph:mensch(ph,P['p0m0']))
for v in(0,1):
    q='lv'[v];FIG['t1'+q]=(42,31,17,6,lambda ph,v=v:karre(ph,v));FIG['t2'+q]=(78,50,34,4,lambda ph,v=v:wagen(ph,v))
FIG['t4v']=(56,38,23,1,lambda ph:oldtimer('l_gruen',True));FIG['t3v']=(68,46,30,1,lambda ph:lkw(0));FIG['t5v']=(68,46,30,1,lambda ph:lkw(1));FIG['t6v']=(68,42,30,1,lambda ph:lkw(2));FIG['t7v']=(68,44,30,1,lambda ph:bus())
for i,(l,a) in enumerate((('l_silber',0),('l_blau',2),('l_rot',0),('l_weiss',2),('l_beige',3),('l_schwarz',0))):FIG[f'a{i}']=(46,32,20,1,lambda ph,l=l,a=a:pkw(l,a))
FIG['a6']=(46,35,19,1,lambda ph:oldtimer('l_schwarz'));FIG['a7']=(46,35,19,1,lambda ph:oldtimer('l_rot'))
for e in range(6):FIG[f'so{e}']=(36,34,11,6,lambda ph,e=e:soldat(ph,e))
def bogen(name,O,sc=3,nur=None):
    cw,ch,ox,fr,f=FIG[name];S=bpy.context.scene;W,Hh=cw*fr,ch*8;oy=ch-(6 if name[0]=='p' or name[:2] in('so','t0') else 10 if name[:2]=='t1' else 16 if name[:2] in('t2','t3','t5','t6','t7') else 12)
    for d in range(8):
        for k in range(fr):
            alt=len(S.collection.objects);f(k/fr*2*pi);sx=k*cw+ox-W/2;sy=d*ch+oy-Hh/2;t=Vector((.70711,.70711,0))*(sx/45.2548)+Vector((.70711,-.70711,0))*(sy/22.6274);M=Matrix.Translation(t)@Matrix.Rotation(-d*pi/4,4,'Z')
            bpy.context.view_layer.update()
            for o in S.collection.objects[alt:]:o.matrix_world=M@o.matrix_world
    me=bpy.data.meshes.new('g');q=40;me.from_pydata([(-q,q,0),(q,q,0),(q,-q,0),(-q,-q,0)],[],[(0,1,2,3)]);obj(me).is_shadow_catcher=True
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;c.type='ORTHO';c.sensor_fit='HORIZONTAL' if W>=Hh else 'VERTICAL';c.ortho_scale=max(W,Hh)/45.2548;c.clip_end=400;o.location=Vector((.61237,-.61237,.5))*100;o.rotation_euler=(pi/3,0,pi/4)
    S.render.resolution_x=W*sc;S.render.resolution_y=Hh*sc;S.render.filepath=f'{O}/f_{name}.png';bpy.ops.render.render(write_still=True);json.dump({'fig':1,'cw':cw,'ch':ch,'ox':ox,'oy':oy,'fr':fr,'sc':sc},open(f'{O}/f_{name}.json','w'))
if __name__=='__main__':
    import time,traceback
    O=sys.argv[2] if len(sys.argv)>2 else lib.OUT;os.makedirs(O,exist_ok=True);w=sys.argv[1] if len(sys.argv)>1 else 'all';lib.SAMPLES=48
    for n in FIG:
        if w!='all' and not any(n.startswith(q) for q in w.split(',')):continue
        t=time.time()
        try:R.seed(n);anfang();bogen(n,O);print('OK',n,round(time.time()-t,1),flush=True)
        except Exception:print('FEHLER',n,traceback.format_exc()[-700:],flush=True)
