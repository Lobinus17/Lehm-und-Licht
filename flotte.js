// Flotte: Schiffstypen, Werft, selbst gesteuerte Schiffe und Trupps, Gefechte in Echtzeit
// SCH: [Name, Epoche, h Handel / k Krieg, Laderaum oder Soldaten, Tempo, Leben, Kampf, Reichweite, Kosten, Bauzeit, Bild, Beschreibung]
const SCH={
h1:['Galeere',1,'h',20,7,55,0,0,{holz:30,gold:150},18,'s1','Klein und schnell gebaut.'],
g1:['Rundschiff',1,'h',36,5.8,80,0,0,{holz:55,gold:280},30,'gs1','Viel Laderaum, aber gemächlich.'],
l1:['Liburne',1,'k',5,9.4,50,5,7,{holz:35,gold:200},18,'lk1','Flink, für Jagd und Spähfahrten.'],
k1:['Kriegsgaleere',1,'k',10,7.6,90,8,8,{holz:50,gold:300},28,'kr1','Trägt zehn Soldaten und hält viel aus.'],
h2:['Kogge',2,'h',40,8.4,90,0,0,{holz:40,tuch:10,gold:400},22,'s2','Verlässlich bei jedem Wind.'],
g2:['Karacke',2,'h',68,7,130,0,0,{holz:80,tuch:20,gold:750},36,'gs2','Drei Masten und ein tiefer Bauch.'],
l2:['Brigg',2,'k',5,11,85,9,8,{holz:50,tuch:14,werkzeug:4,gold:550},22,'lk2','Holt fast jedes Schiff ein.'],
k2:['Fregatte',2,'k',10,9,150,14,9,{holz:70,tuch:20,werkzeug:8,gold:800},34,'kr2','Schwere Breitseite, zehn Soldaten.'],
h3:['Dampfer',3,'h',70,11.5,140,0,0,{stahl:20,holz:20,gold:1200},26,'s3','Fährt auch gegen den Wind.'],
g3:['Frachtdampfer',3,'h',125,9.4,200,0,0,{stahl:42,holz:20,gold:2200},42,'gs3','Eigene Ladebäume, riesige Luken.'],
l3:['Torpedoboot',3,'k',5,15,120,16,9,{stahl:26,kohle:10,gold:1500},26,'lk3','Klein, schnell und gefährlich.'],
k3:['Panzerkreuzer',3,'k',10,11.5,260,24,10,{stahl:45,kohle:20,gold:2200},42,'kr3','Dick gepanzert, zehn Soldaten.'],
h4:['Frachter',4,'h',120,14,220,0,0,{stahl:40,gold:2500},30,'s4','Der Alleskönner im Handel.'],
g4:['Containerschiff',4,'h',220,12,320,0,0,{stahl:85,elektronik:4,gold:4800},50,'gs4','Eine schwimmende Lagerhalle.'],
l4:['Patrouillenboot',4,'k',5,19,190,26,10,{stahl:42,elektronik:4,gold:2800},30,'lk4','Schneller als alles andere auf See.'],
k4:['Zerstörer',4,'k',10,14.5,420,40,12,{stahl:70,elektronik:8,gold:4500},50,'kr4','Das stärkste Schiff der Meere.']};
const standard=(kr,e=S.era)=>(kr?'k':'h')+Math.max(1,e);
const typ=s=>SCH[s.ty]||SCH[standard(s.kr)],hpMax=s=>typ(s)[5],leben=s=>s.hp==null?hpMax(s):s.hp,platz=s=>s.kr?typ(s)[3]:0;
const anBord=s=>(s.tr||[]).reduce((n,t)=>n+mann(t),0),mann=t=>Math.ceil(t.f/UNIT[t.e][1]-.001);
const bereit=()=>kriegs().filter(s=>s.m=='idle'&&!(s.tr&&s.tr.length)&&!(s.leck>S.t)&&leben(s)>hpMax(s)*.4);
const werften=()=>S.b.filter(b=>b.k=='werft'&&b.con&&b.quay>=0),inBau=kr=>S.b.reduce((n,b)=>n+(b.k=='werft'&&b.q||[]).filter(k=>(SCH[k][2]=='k')==!!kr).length,0);
const LISTE=()=>Object.keys(SCH).filter(k=>SCH[k][1]<=S.era&&SCH[k][1]>=S.era-1);
const fehltT=l=>'Es fehlt: '+l.map(g=>g=='gold'?'Gold':G[g]).join(', ');
function bauen(b,k){const t=SCH[k];if(!t||t[1]>S.era)return'Dieses Schiff gibt es noch nicht';if(!b||!b.con)return'Die Werft braucht einen Weg';if(b.quay<0)return'Die Werft liegt nicht am offenen Meer';const kr=t[2]=='k';if(kr&&!has('krieg'))return'Erforsche zuerst die Kriegskunst';if((b.q||[]).length>=8)return'Diese Werft hat genug Aufträge';if(kr?kriegs().length+inBau(1)>=KFLOTTE:handel().length+inBau(0)>=FLOTTE)return'Mehr als '+(kr?KFLOTTE+' Kriegsschiffe':FLOTTE+' Handelsschiffe')+' gehen nicht';const l=lack(t[8]);if(l.length)return fehltT(l);pay(t[8]);(b.q=b.q||[]).push(k);return''}
function abbruch(b,i){const k=(b.q||[])[i];if(!k)return;b.q.splice(i,1);if(!i)b.qp=0;for(const g in SCH[k][8])g=='gold'?S.gold+=SCH[k][8][g]:S.stock[g]=Math.max(S.stock[g],Math.min(cap(),S.stock[g]+SCH[k][8][g]))}
function stapellauf(b,k){const s={i:S.nid++,m:'idle',is:-1,cargo:{},d:0,ty:k};if(SCH[k][2]=='k')s.kr=1;S.ships.push(s);if(!hafen())losmachen(s,b.quay);say(SCH[k][0]+' läuft vom Stapel.','goal');return s}
// Umbau auf das heutige Modell gleicher Art, zum halben Preis
const neuTyp=s=>{const k=(s.ty||standard(s.kr))[0]+S.era;return SCH[k]&&SCH[k][1]>typ(s)[1]?k:null},umPreis=s=>{const k=neuTyp(s),o={};for(const g in SCH[k][8])o[g]=Math.ceil(SCH[k][8][g]/2);return o};
function umbau(s){const k=neuTyp(s);if(!k)return'Dieses Schiff ist auf dem neuesten Stand';if(s.m!='idle')return'Das Schiff muss dafür im Hafen liegen';if(!werften().length)return'Dafür brauchst du eine Werft';const p=umPreis(s),l=lack(p);if(l.length)return fehltT(l);pay(p);s.ty=k;delete s.hp;return''}
// ---- Orte
const hafen=()=>S.b.find(b=>b.k=='hafen'&&b.con&&b.quay>=0);
const feldO=(x,y)=>id(Math.max(0,Math.min(N-1,Math.floor(x))),Math.max(0,Math.min(N-1,Math.floor(y))));
const seeO=o=>S.T[o]==2&&SEA[o]>=0&&!RD[o]&&!RL[o],landO=o=>(!ZU(S.T[o])||NASS(S.T[o])&&RD[o]&&!RL[o])&&!BM[o]&&!(PM&&PM[o]&&PM[o]!=9);
function naechst(x,y,ok,R,weg){let b=-1,bd=1e9;for(let d=0;d<=R&&d<=bd;d++)for(let j=-d;j<=d;j++)for(let i=-d;i<=d;i+=Math.abs(j)==d?1:2*d||1){const X=Math.floor(x)+i,Y=Math.floor(y)+j;if(!inM(X,Y))continue;const o=id(X,Y),e=Math.hypot(X+.5-x,Y+.5-y);if(e<bd&&ok(o)&&!(weg&&weg.has(o))){b=o;bd=e}}return b}
const mitte=o=>[o%N+.5,(o/N|0)+.5],nahO=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
// Fußweg über Land: Straßen, Wiesen, Wald und Brücken, nicht durch Häuser oder Berge
function landWeg(a,z){const d=new Int32Array(N*N).fill(-1),q=new Int32Array(N*N);let h=0,n=1;q[0]=z;d[z]=z;while(h<n&&d[a]<0){const p=q[h++],x=p%N,y=p/N|0;for(const[u,v]of D4){const X=x+u,Y=y+v;if(!inM(X,Y))continue;const o=id(X,Y);if(d[o]<0&&(o==a||landO(o))){d[o]=p;q[n++]=o}}}
  if(d[a]<0)return null;const r=[a];while(r[r.length-1]!=z)r.push(d[r[r.length-1]]);let c=r.map(mitte);for(let k=0;k<3;k++)c=c.map((p,i)=>i&&i<c.length-1?[(c[i-1][0]+2*p[0]+c[i+1][0])/4,(c[i-1][1]+2*p[1]+c[i+1][1])/4]:p);return c}
const amWeg=(w,d)=>{const m=w.length-1;d=Math.max(0,Math.min(m,d));const i=Math.min(Math.max(0,m-1),d|0),f=d-i,a=w[i],b=w[i+1]||a;return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]};
// ---- Schiffe übernehmen und befehligen
function losmachen(s,o,x,y){const h=harbour();if(o==null&&s.m=='idle'&&s.lx!=null&&seeO(feldO(s.lx,s.ly))){o=feldO(s.lx,s.ly);x=s.lx;y=s.ly}if(o==null)o=h?h.quay:-1;if(o<0)return false;const c=x==null?mitte(o):[x,y];Object.assign(s,{m:'frei',x:c[0],y:c[1],dir:s.dir??1,w:null,wd:0,o:null,is:-1,p:null,d:0,back:0,wait:0});delete s.stop;return true}
// Darf der Spieler ans Ruder? x,y: wo das Schiff gerade zu sehen ist
function ruder(s,x,y){if(s.m=='frei')return'';if(s.zug)return'Dieses Schiff ist auf einem Feldzug';if(s.m=='settle'&&s.p&&!s.back)return'An Bord sind Siedler, das Schiff hat ein Ziel';if(s.leck&&!s.kr)return'Das Schiff ist beschädigt und kehrt heim';if(x==null&&s.p){[x,y]=ort(s)}let o=x==null?null:naechst(x,y,seeO,6);if(o!=null&&o<0)o=null;return losmachen(s,o)?'':'Dafür brauchst du einen Hafen'}
function fahren(s,o,befehl){const a=naechst(s.x,s.y,seeO,8);if(a<0||o<0)return'Dorthin führt kein Seeweg';const w=a==o?[[s.x,s.y],mitte(o)]:seaPath(a,o);if(!w)return'Dorthin führt kein Seeweg';w[0]=[s.x,s.y];s.w=w;s.wd=0;s.o=befehl||null;return''}
// Eine Gruppe folgt dem Weg des ersten Schiffes und verteilt sich am Ziel
function gruppe(L,x,y,befehl){let e='',weg=null;const da=new Set;for(const s of L){const o=naechst(x,y,seeO,14,da);if(o<0)return'Dorthin führt kein Seeweg';for(let j=-1;j<2;j++)for(let i=-1;i<2;i++)da.add(o+i+j*N);if(weg&&nahO([s.x,s.y],weg[0])<9&&weg.length>14){s.w=[[s.x,s.y],...weg.slice(5,-3),mitte(o)];s.wd=0;s.o=befehl?{...befehl}:null}else{const f=fahren(s,o,befehl?{...befehl}:null);if(f)e=f;else if(!weg)weg=s.w}}return e}
// ---- Feinde: Piratenschiff, Kriegsflotte, Festung, Hauptstadt
const fOrt=z=>{if(z.k=='raid')return RAID&&RAID.p.length>1?ort(RAID):null;if(z.k=='vz')return VZ?ort(VZ):null;const P=zuZiel(z.z);return P&&P.f&&(z.z<0?!P.aus:P.krieg)?[P.f[0]+1.5,P.f[1]+1.5]:null};
const feinde=()=>{const l=[];if(RAID)l.push({k:'raid'});if(VZ&&VZ.ph!='heim')l.push({k:'vz'});if(S.pir&&!S.pir.aus&&S.pir.f)l.push({k:'fort',z:-1});for(const V of S.volk||[])if(V.krieg&&V.f)l.push({k:'fort',z:V.k});return l};
const zielName=z=>z.k=='raid'?'das Piratenschiff':z.k=='vz'?'die feindliche Flotte':z.z<0?'die Festung':'die Hauptstadt';
function jagen(s,z){const p=fOrt(z);if(!p)return'Das Ziel ist nicht mehr da';const o=z.k=='fort'?naechst(...mitte(zuZiel(z.z).quay),seeO,8):naechst(...p,seeO,8);return fahren(s,o,{t:'an',z,neu:0})}
// ---- Trupps an Land
const TRMAX=16,TRN=10;
function trupp(o,e,f){const c=mitte(o),t={i:S.nid++,e,f,x:c[0],y:c[1],dir:1,w:null,wd:0,o:null};S.tr.push(t);return t}
function besteSoldaten(n){const r=[];for(let e=4;e>0&&n>0;e--){const m=Math.min(n,Math.floor(S.arm[e]||0));if(m>0){S.arm[e]-=m;r.push({e,f:m*UNIT[e][1]});n-=m}}return r}
function aufstellen(b){if(!b||!b.con)return'Die Kaserne braucht einen Weg';if(S.tr.length>=TRMAX)return'Mehr als '+TRMAX+' Trupps gehen nicht';if(ZUG)return'Deine Flotte ist schon im Einsatz';if(!Object.values(S.arm).some(n=>n>=1))return'In den Kasernen ist kein Soldat frei';let e=4;while(!(S.arm[e]>=1))e--;const n=Math.min(TRN,Math.floor(S.arm[e])),o=naechst(b.x+1.5,b.y+3.5,landO,9,new Set(S.tr.map(t=>feldO(t.x,t.y))));if(o<0)return'Vor der Kaserne ist kein Platz';S.arm[e]-=n;return trupp(o,e,n*UNIT[e][1])}
const daheim=(x,y)=>{const i=ISL[feldO(x,y)];return i<0||S.isl[i].st>1};
function aufloesen(t){if(!daheim(t.x,t.y))return'Das geht nur auf deinen eigenen Inseln';S.arm[t.e]=(S.arm[t.e]||0)+mann(t);S.tr=S.tr.filter(q=>q!=t);return''}
function gehen(t,o,befehl){const a=naechst(t.x,t.y,landO,3);if(a<0||o<0)return'Dorthin kommt der Trupp nicht';const w=a==o?[[t.x,t.y],mitte(o)]:landWeg(a,o);if(!w)return'Zu Fuß geht es dorthin nicht. Lade den Trupp auf ein Schiff.';w[0]=[t.x,t.y];t.w=w;t.wd=0;t.o=befehl||null;return''}
function marsch(L,x,y,befehl){const da=new Set;let e='';for(const t of L){const o=naechst(x,y,landO,12,da);if(o<0)return'Dorthin kommt der Trupp nicht';for(let j=-1;j<2;j++)for(let i=-1;i<2;i++)da.add(o+i+j*N);const f=gehen(t,o,befehl?{...befehl}:null);if(f)e=f}return e}
const sOrt=s=>s.m=='frei'?[s.x,s.y]:s.m=='idle'&&harbour()?mitte(harbour().quay):null;
function anBordGehen(t,s){if(!s.kr)return'Soldaten fahren nur auf Kriegsschiffen';const p=sOrt(s);if(!p||s.zug)return'Das Schiff muss dafür im Hafen oder vor der Küste liegen';if(platz(s)-anBord(s)<mann(t))return'Auf '+typ(s)[0]+' ist nur noch Platz für '+Math.max(0,platz(s)-anBord(s))+' Soldaten';const o=naechst(...p,landO,8);if(o<0)return'Das Schiff liegt zu weit vom Ufer';return gehen(t,o,{t:'bord',s:s.i})}
// Soldaten direkt aus der Kaserne laden, solange das Schiff an einer eigenen Anlegestelle liegt
const anKai=s=>s.m=='idle'&&!!harbour()||s.m=='frei'&&S.b.some(b=>(b.k=='hafen'||b.k=='werft'||b.k=='neben'&&b.gi!=null)&&b.con&&b.quay>=0&&nahO(mitte(b.quay),[s.x,s.y])<9);
function soldatenLaden(s){if(!s.kr)return'Soldaten fahren nur auf Kriegsschiffen';if(ZUG)return'Deine Flotte ist schon im Einsatz';if(!anKai(s))return'Das Schiff muss dafür in einem eigenen Hafen liegen';const n=platz(s)-anBord(s);if(n<1)return'Das Schiff ist voll besetzt';const r=besteSoldaten(n);if(!r.length)return'In den Kasernen ist kein Soldat frei';if(s.m=='idle')losmachen(s);s.tr=[...(s.tr||[]),...r];return''}
function landen2(s,x,y,z){const o=naechst(x,y,seeO,16);if(o<0)return'Dort kann kein Schiff anlegen';return fahren(s,o,{t:'land',x,y,z})}
function absetzen(s,z){const o=naechst(s.x,s.y,landO,9);if(o<0)return'Zu weit vom Ufer: Fahr näher heran';const I=S.isl[ISL[o]],neu=[],da=new Set;for(const q of s.tr||[]){if(S.tr.length>=TRMAX)return'Mehr als '+TRMAX+' Trupps gehen nicht';const p=naechst(...mitte(o),landO,5,da);neu.push(trupp(p<0?o:p,q.e,q.f));da.add(p)}s.tr=[];if(z){if(z.z!=null)angehen(neu,z.z);else marsch(neu,z.x,z.y)}return''}
function angehen(L,z){const p=fOrt({k:'fort',z});return p?marsch(L,p[0],p[1]+1.5,{t:'sturm',z}):'Dieses Ziel kannst du nicht angreifen'}
// ---- Handel und Entdecken von Hand
function entdecken(i){const I=S.isl[i];if(I.st)return;if(I.vo!=null)return treffen(I.vo,0);I.st=1;dirty=true;say(I.pi?'Die Totenkopfinsel ist entdeckt: Hier hausen die Piraten!':'Neue Insel entdeckt: '+iName(I)+'. '+(I.gr?INSEL[I.g][1]+'. Platz für eine ganze Stadt!':'Hier gibt es '+INSEL[I.g][1]+'.'),I.pi?'bad':'tech')}
function gruenden(i,L){const I=S.isl[i];I.st=2;if(I.gr){const b=siedeln(L[0],L[1]);say('Siedlung '+iName(I)+' gegründet! Hier kannst du alles bauen wie zu Hause, das Lager teilt ihr euch.','goal');return b}const b=addB('posten',L[0],L[1]);refresh();for(const o of ring(b.x,b.y,2))if(WIESE(S.T[o])&&!BM[o]){S.roads.push(o);S.T[o]=0}refresh();say('Kolonie '+iName(I)+' gegründet. Baue dort Betriebe am Weg des Außenpostens.','goal');return b}
const inselBei=s=>S.isl.findIndex(I=>I.st==1&&I.vo==null&&!(I.pi&&!S.pir.aus)&&Math.hypot(I.x-s.x,I.y-s.y)<I.R+9);
function siedelnHier(s){const i=inselBei(s);if(i<0)return'Fahr dichter an eine erkundete, freie Insel';const k=sPreis(i);if(lack(k).length)return fehltT(lack(k));const L=landen(i,S.isl[i].gr?3:2,{quay:feldO(s.x,s.y)});if(!L)return'Hier ist kein Platz zum Siedeln';pay(k);gruenden(i,L);return''}
const postenBei=s=>S.b.find(b=>b.k=='posten'&&b.quay>=0&&nahO(mitte(b.quay),[s.x,s.y])<9),lager2=s=>Math.floor(Object.values(s.cargo||{}).reduce((a,b)=>a+b,0));
function ladenWare(s){const p=postenBei(s);if(!p)return'Hier liegt keine deiner Kolonien';let r=typ(s)[3]-lager2(s),n0=0;for(const g of Object.keys(p.hold).filter(g=>p.hold[g]>=1).sort((x,y)=>S.stock[x]-S.stock[y])){const n=Math.min(r,Math.floor(p.hold[g]));if(n<1)continue;p.hold[g]-=n;s.cargo[g]=(s.cargo[g]||0)+n;r-=n;n0+=n}return n0?'':r<1?'Der Laderaum ist voll':'Die Kolonie hat gerade nichts zu laden'}
function loeschen(s){let n=0;for(const g in s.cargo){const m=Math.min(s.cargo[g],Math.max(0,cap()-S.stock[g]));S.stock[g]+=m;s.cargo[g]-=m;note(g,m,0);n+=m;if(s.cargo[g]<.01)delete s.cargo[g]}return Math.floor(n)}
function heimfahrt(s){const h=harbour();return h?fahren(s,naechst(...mitte(h.quay),seeO,6),{t:'heim'}):'Dafür brauchst du einen Hafen'}
// ---- Ablauf
let KF=[],flT=0;const kr1=()=>1+E.ka;
const feldHeer=()=>{let n=0,k=0;for(const t of S.tr||[]){n+=mann(t);k+=t.f}for(const s of S.ships)for(const t of s.tr||[]){n+=mann(t);k+=t.f}return{n,k}};
const wehr=()=>{const h=harbour(),q=h?mitte(h.quay):[N/2,N/2];return S.tr.filter(t=>nahO([t.x,t.y],q)<45&&ISL[feldO(t.x,t.y)]<0).reduce((n,t)=>n+t.f,0)+S.ships.filter(s=>s.kr&&s.m=='frei'&&nahO([s.x,s.y],q)<30).reduce((n,s)=>n+typ(s)[6]*.45,0)};
function schaden(s,d){s.hp=leben(s)-d;if(s.hp>0)return false;const n=anBord(s);S.ships=S.ships.filter(q=>q!=s);KF.push({x:s.x,y:s.y,r:2,t:2.5});say(typ(s)[0]+' ist gesunken'+(n?', '+n+' Soldaten sind verloren':'')+'.','bad');return true}
function flotte(dt){KF=KF.filter(k=>(k.t-=dt)>0);const st=stuermt();
  for(const b of S.b)if(b.k=='werft'&&b.con&&b.q&&b.q.length){b.qp=(b.qp||0)+dt*(1+E.au)*Math.max(.3,S.lab)/SCH[b.q[0]][9];if(b.qp>=1){b.qp=0;stapellauf(b,b.q.shift())}}
  const pr=(flT+=dt)>.5;if(pr)flT=0;
  for(const s of S.ships){if(s.m!='frei'){if(s.hp!=null&&s.m=='idle'){s.hp+=dt*hpMax(s)*.025;if(s.hp>=hpMax(s))delete s.hp}continue}
    if(s.w){const m=s.w.length-1,a=amWeg(s.w,s.wd);s.wd=Math.min(m,s.wd+dt*typ(s)[4]*(1+E.sf)*(st?.55:1));const b=amWeg(s.w,Math.min(m,s.wd+.6)),v=[b[0]-a[0],b[1]-a[1]];[s.x,s.y]=amWeg(s.w,s.wd);if(Math.hypot(...v)>.05)s.dir=((Math.round(Math.atan2(v[1],v[0])/(Math.PI/4))%8)+8)%8;if(s.wd>=m){s.w=null;angekommen(s)}}
    if(s.m!='frei')continue;if(pr){S.isl.forEach((I,i)=>{if(I.st<1&&Math.hypot(I.x-s.x,I.y-s.y)<I.R+11)entdecken(i)});if(s.hp!=null&&anKai(s)){s.hp+=hpMax(s)*.0125;if(s.hp>=hpMax(s))delete s.hp}}
    // Wer wartet, greift nahe Gegner von selbst an
    if(pr&&s.kr&&!s.o&&!s.w)for(const z of[{k:'raid'},{k:'vz'}]){const p=fOrt(z);if(p&&(z.k=='raid'||VZ.ph!='heim')&&nahO(p,[s.x,s.y])<17){jagen(s,z);break}}
    if(s.o&&s.o.t=='an'){const p=fOrt(s.o.z);if(!p){s.o=null;s.w=null}else if(s.o.z.k!='fort'){if(nahO(p,[s.x,s.y])<typ(s)[7]*.6)s.w=null;else if((s.o.neu+=dt)>1.6){const e=jagen(s,s.o.z);if(e)s.o=null}}}}
  for(const t of[...S.tr]){if(!t.w)continue;const m=t.w.length-1,a=amWeg(t.w,t.wd);t.wd=Math.min(m,t.wd+dt*1.9);const b=amWeg(t.w,Math.min(m,t.wd+.6)),v=[b[0]-a[0],b[1]-a[1]];[t.x,t.y]=amWeg(t.w,t.wd);if(Math.hypot(...v)>.05)t.dir=((Math.round(Math.atan2(v[1],v[0])/(Math.PI/4))%8)+8)%8;
    const P=t.o&&t.o.t=='sturm'&&fOrt({k:'fort',z:t.o.z});if(P&&nahO(P,[t.x,t.y])<4.2)t.w=null;if(t.wd>=m){t.w=null;if(t.o&&t.o.t=='bord'){const s=S.ships.find(s=>s.i==t.o.s),p=s&&sOrt(s);t.o=null;if(p&&!s.zug&&nahO(p,[t.x,t.y])<10&&platz(s)-anBord(s)>=mann(t)){if(s.m=='idle')losmachen(s);s.tr=[...(s.tr||[]),{e:t.e,f:t.f}];S.tr=S.tr.filter(q=>q!=t);say(mann(t)+' Soldaten sind an Bord.')}else say('Das Schiff ist weg oder voll, der Trupp wartet am Ufer.')}else if(t.o&&t.o.t!='sturm')t.o=null}}
  gefechte(dt)}
function angekommen(s){const o=s.o;if(!o)return;if(o.t=='heim'){const n=loeschen(s);if(s.tr&&s.tr.length){for(const t of s.tr)S.arm[t.e]=(S.arm[t.e]||0)+mann(t);s.tr=[]}Object.assign(s,{m:'idle',o:null,w:null,is:-1,p:null,d:0});if(n)say(typ(s)[0]+' ist zurück und hat '+n+' Waren gelöscht.');return}
  if(o.t=='patr'){[o.a,o.b]=[o.b,o.a];const f=fahren(s,o.a,o);if(f)s.o=null;return}if(o.t=='land'){s.o=null;const f=absetzen(s,o.z!=null?{z:o.z}:{x:o.x,y:o.y});say(f||'Die Truppen sind an Land.',f?'bad':'');return}if(o.t=='post'){s.o=null;const f=ladenWare(s);say(f||'Geladen: '+lager2(s)+' Waren.');return}if(o.t!='an')s.o=null}
function patrouille(s,x,y){const z=naechst(x,y,seeO,14),a=naechst(s.x,s.y,seeO,8);return z<0||a<0?'Dorthin führt kein Seeweg':fahren(s,z,{t:'patr',a:z,b:a})}
const beute=()=>80+90*S.era;
function gefechte(dt){const K=S.ships.filter(s=>s.kr&&s.m=='frei'),D=()=>dt*(.7+Math.random()*.6);
  // Seegefecht gegen ein Piratenschiff oder eine Kriegsflotte
  for(const z of[{k:'raid'},{k:'vz'}]){const F=z.k=='raid'?RAID:VZ;if(!F||F.ph=='heim'&&z.k=='vz')continue;const p=fOrt(z);if(!p)continue;if(F.hp==null)F.hp=F.hm=z.k=='raid'?55+35*S.era:Math.max(60,F.a*5);const nah=K.filter(s=>nahO(p,[s.x,s.y])<typ(s)[7]);if(!nah.length)continue;KF.push({x:p[0],y:p[1],r:1.5,t:dt*1.5,s:1});
    let w=0;for(const s of nah){w+=typ(s)[6]*(.5+.5*leben(s)/hpMax(s));s.im=S.t;KF.push({x:s.x,y:s.y,r:.8,t:dt*1.5,s:2})}F.im=S.t;const v0=F.hp;F.hp-=w*.24*kr1()*D();const opfer=nah.sort((a,b)=>nahO(p,[a.x,a.y])-nahO(p,[b.x,b.y]))[0];if(z.k=='vz'){F.a*=Math.max(0,F.hp)/v0;F.n=Math.max(1,Math.ceil(5*F.hp/F.hm))}
    if(F.hp<=0){KF.push({x:p[0],y:p[1],r:2.4,t:3,s:3});const g=beute()*(z.k=='vz'?1.6:1)|0;S.gold+=g;if(z.k=='raid'){const h=S.ships.find(s=>s.i==F.z);if(h&&h.wait>1)h.wait=1;S.pir.n=Math.max(4,S.pir.n-4);RAID=null;say('Das Piratenschiff ist versenkt! Beute: '+g+' Gold.','goal')}else{const V=S.volk[F.v];V.n=Math.max(5,V.n*.6);V.kl--;V.na=S.t+300+Math.random()*200;VZ=null;say('Die Kriegsflotte der '+VOLK[V.k].name+' ist geschlagen! Beute: '+g+' Gold.','goal');if(V.kl<=0){V.bitte={t:'frieden',bis:S.t+400};say('Die '+VOLK[V.k].name+' sind kriegsmüde und bieten Frieden an.','tech')}}continue}
    schaden(opfer,(z.k=='raid'?(9+6*S.era)*.13:F.a*.12)*D()/kr1())}
  // Festung und Hauptstädte: Schiffe beschießen sie, Trupps stürmen sie
  for(const z of feinde()){if(z.k!='fort')continue;const P=zuZiel(z.z),p=fOrt(z);if(!p||ZUG&&ZUG.z==z.z&&ZUG.ph=='kampf')continue;const L=S.tr.filter(t=>nahO(p,[t.x,t.y])<6.2),Q=K.filter(s=>nahO(p,[s.x,s.y])<typ(s)[7]+3);if(!L.length&&!Q.length)continue;P.im=S.t;P.v0=Math.max(P.v0||0,P.n);const unten=.4*(z.z<0?pZiel():vZiel(z.z));
    for(const s of Q){if(P.n>unten)P.n=Math.max(unten,P.n-typ(s)[6]*.011*kr1()*D());s.im=S.t;KF.push({x:s.x,y:s.y,r:.7,t:dt*1.5,s:4})}KF.push({x:p[0],y:p[1],r:1.7,t:dt*1.5,s:5});
    if(Q.length){const s=Q.sort((a,b)=>nahO(p,[a.x,a.y])-nahO(p,[b.x,b.y]))[0];schaden(s,P.n*(L.length?.025:.05)*D()/kr1())}
    if(L.length){const A=L.reduce((n,t)=>n+t.f,0),v=P.n*.030*D()/kr1();P.n-=(A+hilfe()*.3)*.030*kr1()*D();for(const t of L){t.im=S.t;const m=mann(t);t.f-=v*t.f/A;t.tot=(t.tot||0)+m-Math.max(0,mann(t));if(t.f<.15*UNIT[t.e][1]){S.tr=S.tr.filter(q=>q!=t);say('Ein Trupp ist gefallen.','bad')}}
      if(P.n<=.6&&S.tr.some(t=>L.includes(t)))sieg(z.z,L.reduce((n,t)=>n+(t.tot||0),0))}}}
// Festung oder Hauptstadt ist gefallen
function sieg(z,tot){const P=zuZiel(z),T=tot?' '+tot+(tot==1?' Soldat ist':' Soldaten sind')+' gefallen.':'';if(z>=0){const g=1000+800*S.era,v=VOLK[z];S.gold+=g;Object.assign(P,{krieg:0,vas:1,han:1,rel:45,n:5,kl:0,bitte:null,hn:S.t+60});if(VZ&&VZ.v==z)VZ=null;say('Sieg! '+v.wer+' unterwirft sich. Beute: '+g+' Gold. Die '+v.name+' zahlen dir ab jetzt '+35*Math.max(1,S.era)+' Gold je Minute Tribut.'+T,'goal')}
  else{const g=1200+900*S.era,i=pInsel(),f=P.f;S.gold+=g;P.aus=1;P.n=0;RAID=null;fremde();for(const V of S.volk)if(V.kon&&!V.krieg)relMit(V,8);S.isl[i].st=2;const b=siedeln(f[0],f[1]);b.name='Freihafen';refresh();for(const k of['gewuerz','wein','werkzeug'])S.stock[k]=Math.min(Math.max(cap(),S.stock[k]),S.stock[k]+30);say('Sieg! Die Totenkopfinsel gehört dir. Beute: '+g+' Gold.'+T+' Baue sie als Freihafen aus.','goal')}dirty=true}
const trRein=l=>Array.isArray(l)?l.filter(t=>t&&UNIT[t.e]&&+t.f>0).slice(0,6).map(t=>({e:+t.e,f:Math.min(200,+t.f)})):[];
function flotteLaden(o,n){n.tr=(Array.isArray(o.tr)?o.tr:[]).filter(t=>t&&UNIT[t.e]&&+t.f>0&&inM(Math.floor(t.x),Math.floor(t.y))).slice(0,TRMAX).map(t=>({i:n.nid++,e:+t.e,f:Math.min(200,+t.f),x:+t.x,y:+t.y,dir:(t.dir|0)&7,w:null,wd:0,o:null}));KF=[]}
