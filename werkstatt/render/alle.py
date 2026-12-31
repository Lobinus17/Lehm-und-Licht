# Rendert alle Bilder neu: python alle.py [Anfang,Anfang|all] [tag|schnee|nacht] [Teil/Anzahl] [Zielordner]
import real,lib,sys,time,traceback,os,math
from lib import R
import schneelib
M=real.MOD;J={}
import models13 as M13
def _da():
    if 'l_rot' not in lib.MATS:M13.stoffe()
def _auto(x,y,mt,q=0):
    _da();a=len(lib.bpy.context.scene.collection.objects);M13.pkw({'red':'l_blau','white':'l_silber'}[mt],0)
    lib.bpy.context.view_layer.update()
    for o in lib.bpy.context.scene.collection.objects[a:]:o.matrix_world=lib.Matrix.Translation((x+.31,-(y+.135),.012))@o.matrix_world
def _mensch(ph,top,hose,*a,arm='geh',sitz=False,**k):_da();M13.mensch(ph,dict(ober={'blue':'k_weiss','red':'k_braun'}.get(top,'k_leinen'),bein='k_dbraun',bart='r_braun'),arm=arm,sitz=sitz)
M['models9'].auto=_auto;M['models12'].mensch=_mensch
for n,(sz,H,f,a,k) in M['models'].NAMES.items():J[n]=('models',sz,H,f,a,-k['rot']*math.pi/4 if 'rot' in k else None,70,n[:2] if n[0]=='s' and not sz else n)
for n,(sz,H,f,a) in M['models2'].LISTE.items():J[n]=('models2',sz,H,f,a,None,70+(sz>4)*70,n)
for n,(f,k) in M['models3'].D.items():J[n]=('models3',1,48,f,(k,),None,70,n)
for q in('models4','models5'):
    for n,(sz,H,f,a) in M[q].D.items():J[n]=(q,sz,H,f,a,None,70,n)
for q,l,art in(('models6',2,'d'),('models7',5,'a'),('models8',5,'ad'),('models9',5,'a'),('models10',3,'ad'),('models11',3,'d'),('models12',99,''),('models14',3,'ad')):
    for n,v in M[q].D.items():
        sz,H,f=v[:3];a=v[3] if 'a' in art else ();d=v[-1] if 'd' in art else None;J[n]=(q,sz,H,f,a,None if d is None else -d*math.pi/4,70,n[:l])
m0=lambda n:J[n][0]=='models14'
if __name__=='__main__':
    want=sys.argv[1] if len(sys.argv)>1 else 'all';art=sys.argv[2] if len(sys.argv)>2 else 'tag';p,q=map(int,(sys.argv[3] if len(sys.argv)>3 else '0/1').split('/'));O=sys.argv[4] if len(sys.argv)>4 else lib.OUT
    os.makedirs(O,exist_ok=True);L=[n for n in J if (J[n][0]=='models14' or os.path.exists(f'{os.path.dirname(os.path.abspath(__file__))}/out/{n}.json')) and (want=='all' or any(n.startswith(w) for w in want.split(',')))][p::q]
    for n in L:
        if (want=='all' or m0(n)) and os.path.exists(f'{O}/{n}.json'):continue
        m,sz,H,f,a,rot,right,seed=J[n];t=time.time();lib.NACHT=art=='nacht';lib.SAMPLES=56 if art=='tag' else 32
        try:
            R.seed(seed);lib.NR.seed(seed);real.neuer_reset(m);f(*a);da=set();C=lib.bpy.context.scene.collection.objects
            for o in list(C):
                # doppelt gesetzte Fenster würden sonst schwarz
                if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('lit') and len(o.data.vertices):
                    q=tuple(round(v,3) for v in o.data.vertices[0].co)
                    if q in da:lib.bpy.data.objects.remove(o)
                    else:da.add(q)
            if art=='nacht':lib.nachtlicht()
            if art=='schnee':schneelib.weiss_alles()
            lib.OUT=O;lib.shoot(n,sz,H,right=right,rot=rot,sc=2 if art=='tag' else 1);print('OK',n,round(time.time()-t,1),flush=True)
        except Exception:print('FEHLER',n,traceback.format_exc()[-600:],flush=True)
