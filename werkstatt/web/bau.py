#!/usr/bin/env python3
"""Baut die Web-App aus den Spieldateien: python3 bau.py QUELLE ZIEL"""
import sys,os,shutil,hashlib,json,re
Q,Z=map(os.path.abspath,sys.argv[1:3]);W=os.path.dirname(os.path.abspath(__file__))
os.makedirs(Z+'/bild',exist_ok=True)
for f in('spiel.js','logik.js','bilder.js','klang.js','auftrag.js','staat.js','flotte.js','leute.webp'):shutil.copy(f'{Q}/{f}',Z)
n=int(re.search(r'BOGEN=(\d+)',open(Q+'/bilder.js').read()).group(1))
for k in range(n):
    for a in('bogen','nacht','schnee'):shutil.copy(f'{Q}/bild/{a}{k}.webp',Z+'/bild')
T=[f for f in re.search(r"const t=\[(.*?)\]",open(Q+'/spiel.js').read()).group(1).replace("'",'').split(',')]
os.makedirs(Z+'/tex',exist_ok=True)
for t in T:shutil.copy(f'{Q}/tex/{t}.webp',Z+'/tex')
for o in('schrift','symbol'):shutil.copytree(f'{W}/{o}',f'{Z}/{o}',dirs_exist_ok=True)
shutil.copy(W+'/app.js',Z)
h=open(Q+'/index.html').read()
h=re.sub(r'<meta name="claude:search"[^>]*>\n','<meta name="description" content="Aufbauspiel: Führe deine Inselstadt von der Steinzeit bis zur Moderne.">\n',h)
h,k=re.subn(r'<link href="https://fonts[^>]*>','''<link rel="stylesheet" href="schrift/schrift.css">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="symbol/192.png"><link rel="apple-touch-icon" href="symbol/180.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Lehm und Licht">
<meta name="theme-color" content="#174c5a">''',h);assert k==1
a='<script src="spiel.js"></script>';assert a in h;h=h.replace(a,a+'<script src="app.js"></script>')
open(Z+'/index.html','w').write(h)
json.dump({"name":"Lehm und Licht","short_name":"Lehm und Licht","description":"Aufbauspiel von der Steinzeit bis zur Moderne","lang":"de","id":"./","start_url":"./","scope":"./","display":"fullscreen","display_override":["fullscreen","standalone"],"orientation":"any","background_color":"#174c5a","theme_color":"#174c5a","categories":["games"],"icons":[{"src":f"symbol/{g}.png","sizes":f"{g}x{g}","type":"image/png","purpose":z} for g,z in((192,"any"),(512,"any"),(512,"maskable"))]},open(Z+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
D=['index.html','manifest.webmanifest','app.js','bilder.js','logik.js','staat.js','flotte.js','auftrag.js','klang.js','spiel.js','leute.webp']+[f'bild/{a}{k}.webp' for a in('bogen','nacht','schnee') for k in range(n)]+[f'tex/{t}.webp' for t in T]+['schrift/'+f for f in sorted(os.listdir(W+'/schrift')) if not f.endswith('.txt')]+['symbol/180.png','symbol/192.png']
v=hashlib.sha256(b''.join(open(f'{Z}/{f}','rb').read() for f in D)).hexdigest()[:10]
open(Z+'/sw.js','w').write('''// Speichert das ganze Spiel auf dem Gerät. Wird von bau.py erzeugt
const V='lehm-'''+v+'''',D='''+json.dumps(['./']+D)+''';
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>Promise.all(D.map(async f=>{const r=await fetch(f,{cache:'no-cache'});if(!r.ok)throw Error(f);await c.put(f,r)})))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('lehm-')&&n!=V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('message',e=>{if(e.data==='jetzt')self.skipWaiting()});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;e.respondWith(caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
''')
open(Z+'/.nojekyll','w').close();print('Version',v,len(D),'Dateien')
