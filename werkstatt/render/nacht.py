# Lichtbilder: dieselben Modelle, aber nur Fenster, Feuer und Lampen leuchten
from lib import *
import lib,models,models2,models4,models5
os.makedirs(OUT+'/nacht',exist_ok=True);lib.NACHT=True;lib.SAMPLES=40
L={k:(v[0],v[1],v[2],v[3]) for k,v in models.NAMES.items()};L.update(models2.LISTE);L.update(models4.D);L.update(models5.D)
ohne=('wkahl','wald','palme','zyp','fels','ferz','fkohle','fkupfer','fgold','berg','steg','s1','s2','s3','s4','wind','park','stein','lehm','holz_','farm','schaf')
O=lib.OUT
for n,(sz,H,f,a) in L.items():
    if not sz or any(n.startswith(o) for o in ohne) or os.path.exists(f'{O}/nacht/{n}.png'):continue
    R.seed(n);lib.NR.seed(n);reset()
    try:
        f(*a);nachtlicht();lib.OUT=O+'/nacht';shoot(n,sz,H,right=70+(sz>4)*70,below=24,sc=1);lib.OUT=O;print('OK',n,flush=True)
    except Exception:
        import traceback;print('FEHLER',n,traceback.format_exc()[-500:],flush=True)
