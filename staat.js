// Staat: Religion, Regierung, Steuern und Zufriedenheit. Alles wirkt über dieselben Kürzel
// Kürzel: [Name, 1 = mehr ist gut / -1 = mehr ist schlecht, Art: % oder fester Wert]
const WIRK={st:['Steuern',1],wi:['Wissen',1],gl:['Glaube',1],na:['Nahrung',1],ro:['Rohstoffe',1],ha:['Handwerk',1],fi:['Fischer',1],sf:['Schiffe',1],hd:['Handel',1],ka:['Kampfkraft',1],au:['Ausbildung und Schiffbau',1],so:['Sold',-1],un:['Unterhalt',-1],bk:['Baukosten',-1],zu:['Zufriedenheit',1,'p'],mk:['Gold je Marktplatz',1,'p'],bt:['Gold je Betrieb',1,'p'],sh:['Gold je Handelsschiff',1,'p']};
// Religionen: [Name, erste Epoche, letzte Epoche, Beschreibung, Wirkung]
const GOTT={
ahnen:['Ahnenkult',0,1,'Die Alten wachen über das Dorf.',{zu:10,gl:.3,wi:-.2}],
sonne:['Sonnengott',0,2,'Wo sein Licht hinfällt, reift das Korn.',{na:.25,gl:.2,ka:-.15}],
berg:['Berggeister',0,2,'Wer sie ehrt, findet die besten Adern.',{ro:.3,na:-.1}],
flut:['Meeresgöttin',0,2,'Sie füllt die Netze und die Segel.',{sf:.4,fi:.4,ro:-.12}],
herd:['Göttin des Herdes',1,2,'Ein warmes Haus zahlt gern.',{st:.12,zu:4,ka:-.2}],
weis:['Göttin der Weisheit',1,3,'Fragen sind ihr das liebste Gebet.',{wi:.2,ha:-.08}],
krieg:['Gott des Krieges',1,2,'Er verlangt Mut und viele Lanzen.',{ka:.25,au:.3,zu:-8}],
orden:['Orden des Lichts',2,3,'Mönche schreiben ab, was sonst verloren ginge.',{gl:.5,wi:.15,un:.12}],
pilger:['Weg der Pilger',2,3,'Reisende bringen Neuigkeiten und volle Börsen.',{hd:.2,mk:6,ro:-.1}],
fleiss:['Gemeinde der Tätigen',3,4,'Arbeit ist hier eine Form des Betens.',{ha:.18,zu:-6}],
ethik:['Haus der Barmherzigkeit',3,4,'Niemand bleibt allein, das kostet.',{zu:12,st:-.08}],
natur:['Lehre der Natur',4,4,'Wald, Wasser und Boden sind heilig.',{na:.25,zu:6,ha:-.1}],
wege:['Haus der vielen Wege',4,4,'Viele Glauben unter einem Dach.',{zu:8,hd:.15,gl:-.3}],
sterne:['Ruf der Sterne',4,4,'Der Himmel ist nah genug zum Anfassen.',{wi:.25,un:.1}]};
const REGI={
rat:['Ältestenrat',0,0,'Entschieden wird am Feuer, und zwar gemeinsam.',{zu:8,wi:-.1}],
haeupt:['Häuptling',0,0,'Einer spricht, alle packen an.',{ro:.15,ha:.1,zu:-6}],
jagd:['Jagdbund',0,0,'Die besten Jäger führen das Dorf.',{na:.2,au:.2,bk:.1}],
koenig:['Königtum',1,1,'Die Krone sammelt ein und gibt den Takt vor.',{st:.12,au:.1,zu:-5}],
republik:['Republik',1,1,'Bürger streiten auf dem Forum und finden Lösungen.',{wi:.15,hd:.12,zu:3,au:-.2}],
tyrann:['Militärherrschaft',1,1,'Der Feldherr regiert, die Lanzen gehorchen.',{ka:.2,so:-.35,zu:-12}],
lehen:['Lehnswesen',2,2,'Ritter schützen, Bauern liefern.',{na:.15,ro:.12,so:-.3,st:-.1}],
stadt:['Freie Stadt',2,2,'Zünfte und Kaufleute regieren sich selbst.',{ha:.15,hd:.15,ka:-.15}],
kirche:['Klosterstaat',2,2,'Äbte lenken das Land mit ruhiger Hand.',{gl:.6,zu:6,wi:-.12}],
monarch:['Konstitutionelle Monarchie',3,3,'Krone und Verfassung teilen sich die Macht.',{st:.08,zu:5,un:.1}],
parl:['Parlament',3,3,'Lange Debatten, kluge Gesetze.',{wi:.15,zu:8,bk:.12}],
fabrik:['Rat der Fabrikherren',3,3,'Die Schornsteine bestimmen den Kurs.',{ha:.2,bt:2,zu:-12}],
demo:['Demokratie',4,4,'Alle dürfen mitreden, und das tun sie auch.',{zu:12,wi:.1,un:.12,au:-.15}],
techno:['Technokratie',4,4,'Fachleute entscheiden nach Zahlen.',{wi:.3,ha:.08,zu:-7,gl:-.4}],
plan:['Planwirtschaft',4,4,'Alles nach Plan, auch das Mittagessen.',{ro:.2,ha:.12,bk:-.12,hd:-.25,zu:-8}],
handel:['Handelsrepublik',4,4,'Häfen, Börsen und kurze Wege.',{hd:.25,st:.1,sf:.1,ro:-.1,ka:-.1}]};
const ART={
gaben:['Freiwillige Gaben',0,0,'Jeder gibt, was er entbehren kann.',{zu:6,st:-.12}],
beute:['Anteil an der Beute',0,0,'Ein Teil von Jagd und Ernte gehört allen.',{st:.15,na:-.1}],
kopf:['Kopfsteuer',1,1,'Alle zahlen gleich viel.',{st:.12,zu:-6}],
zoll:['Hafenzoll',1,2,'Jedes Schiff zahlt am Kai.',{sh:6,hd:-.1}],
natural:['Naturalabgaben',1,1,'Korn statt Münzen.',{na:.15,st:-.1}],
zehnt:['Zehnt',2,2,'Der zehnte Teil geht an die Tempel.',{gl:.35,st:.05,na:-.08}],
marktz:['Marktzoll',2,3,'Wer verkaufen will, zahlt Standgeld.',{mk:12,hd:-.08}],
grund:['Grundsteuer',2,2,'Haus und Hof werden geschätzt.',{st:.1,bk:.1}],
gewerbe:['Gewerbesteuer',3,4,'Betriebe zahlen mit.',{bt:3,ha:-.08}],
eink:['Einkommensteuer',3,3,'Wer mehr verdient, zahlt mehr.',{st:.12,un:.05,zu:-3}],
schutz:['Schutzzölle',3,3,'Fremde Waren werden teuer, eigene gefragt.',{ha:.12,hd:-.2}],
sozial:['Gestaffelte Steuer',4,4,'Starke Schultern tragen mehr.',{zu:9,st:-.05}],
mwst:['Mehrwertsteuer',4,4,'Ein kleiner Aufschlag auf alles.',{st:.15,zu:-7}],
umwelt:['Umweltabgabe',4,4,'Wer Rauch macht, zahlt dafür.',{zu:6,st:.05,ha:-.08}]};
const SATZ=[['Keine Last',.5,14],['Niedrig',.75,7],['Normal',1,0],['Hoch',1.25,-14],['Erdrückend',1.5,-27]];
const LEHRE={rel:GOTT,reg:REGI,art:ART};
let E={};for(const k in WIRK)E[k]=0;
const staatNeu=()=>({reg:null,art:null,satz:2,zuf:62,umb:0,wahl:{rel:1,reg:1,art:1}});
const alt3=(w,k)=>!!k&&S.era>LEHRE[w][k][2],inZeit=(w,k)=>S.era>=LEHRE[w][k][1]&&S.era<=LEHRE[w][k][2];
// Was eine Wahl gerade bringt: Religion wirkt je nach Verbreitung, Überholtes hilft nur noch halb
function wirkung(w,k){const o={};if(!k)return o;const e=LEHRE[w][k][4],f=w=='rel'?.3+.7*(S.fromm||0):1,v=alt3(w,k);for(const q in e){const gut=e[q]*WIRK[q][1]>0;o[q]=e[q]*f*(v&&gut?.5:1)}if(v)o.zu=(o.zu||0)-5;return o}
function staatRechnen(){for(const k in E)E[k]=0;for(const w in LEHRE){const o=wirkung(w,S[w]);for(const q in o)E[q]+=o[q]}if(S.umb>S.t){E.zu-=12;E.un+=.1}E.zu+=SATZ[S.satz][2]}
const staatPreis=w=>S.wahl[w]||!S[w]?0:w=='rel'?60:w=='reg'?120+180*S.era:60+80*S.era;
// Religion, Regierung oder Steuerart wechseln. Liefert '' oder den Grund, warum es nicht geht
function staatWahl(w,k){const L=LEHRE[w];if(!L||!Object.hasOwn(L,k))return'Das gibt es nicht';if(S[w]==k)return'Das gilt schon';if(!inZeit(w,k))return'Das passt nicht in diese Epoche';const p=staatPreis(w);if(p){if(w=='rel'){if(S.glaube<p)return'Dafür brauchst du '+p+' Glaube';S.glaube-=p}else{if(S.gold<p)return'Dafür brauchst du '+p+' Gold';S.gold-=p}}
  if(w=='reg'&&S.reg&&!S.wahl.reg)S.umb=S.t+90;S[w]=k;S.wahl[w]=0;staatRechnen();return''}
const glauben=k=>!staatWahl('rel',k);
function steuersatz(i){i=+i;if(!SATZ[i]||S.satz===i)return false;S.satz=i;staatRechnen();return true}
// Ein neues Zeitalter: Jede Wahl ist einmal kostenlos
function staatEpoche(){S.wahl={rel:1,reg:1,art:1};staatRechnen();say('Neue Zeiten, neue Ideen: Religion, Regierung und Steuern darfst du jetzt einmal kostenlos wechseln (Knopf „Staat“).','tech')}
const offen=w=>S.wahl[w]&&Object.keys(LEHRE[w]).some(k=>inZeit(w,k)&&k!=S[w])&&(!S[w]||alt3(w,S[w])),staatOffen=()=>offen('rel')||offen('reg')||offen('art');
// Zufriedenheit: läuft langsam auf ihr Ziel zu
function zufTeile(){const o=[['Grundstimmung',55]],a=(n,v)=>{if(Math.abs(v)>=.5)o.push([n,v])};for(const w of['rel','reg','art'])a(S[w]?LEHRE[w][S[w]][0]:'',wirkung(w,S[w]).zu||0);a('Steuersatz: '+SATZ[S.satz][0],SATZ[S.satz][2]);a('Versorgung der Häuser',((S.vers??.8)-.55)*26);if(typeof rufSt=='function'&&S.auf)a('Dein Ansehen',rufSt()*1.5);if(festAn()||segen('fest'))a('Feststimmung',10);if(S.volk&&S.volk.some(V=>V.krieg))a('Krieg',-6);if(S.gold<-50)a('Leere Kasse',-10);if(S.umb>S.t)a('Umbruch nach dem Regierungswechsel',-12);return o}
const zufZiel=()=>Math.max(0,Math.min(100,zufTeile().reduce((s,q)=>s+q[1],0)));
const zufN=z=>z<25?'Unruhen':z<45?'unzufrieden':z<60?'durchwachsen':z<78?'zufrieden':'begeistert';
// Arbeitseifer: über 65 bis +10 %, unter 50 bis −35 %
const eifrig=()=>S.zuf>65?1+(S.zuf-65)*.003:S.zuf<50?Math.max(.65,1-(50-S.zuf)*.009):1;
function staatSekunde(){staatRechnen();const v=S.zuf,z=zufZiel();S.zuf+=Math.max(-.35,Math.min(.35,z-S.zuf));
  if(v>=45&&S.zuf<45)say('Die Leute murren. Schau unter „Staat“ nach, was sie stört.','bad');if(v>=25&&S.zuf<25)say('Unruhen! Betriebe stehen still und Familien ziehen weg. Senke die Steuern oder ändere etwas im Staat.','bad');
  const b=S.b.filter(b=>b.con&&B[b.k].out).length,m=S.b.filter(b=>b.k=='markt'&&b.con).length;return E.bt*b+E.mk*m+E.sh*S.ships.filter(s=>!s.kr).length}
const einsatz=b=>{const d=B[b.k];return 1+(d.cat=='nahrung'&&d.out&&b.k!='fischer'||b.k=='jaeger'||b.k=='schaf'?E.na:0)+(b.k=='fischer'?E.fi+E.na:0)+(d.cat=='rohstoff'||b.k=='kupfer'?E.ro:0)+(d.cat=='handwerk'&&b.k!='jaeger'&&b.k!='schaf'?E.ha:0)};
function staatLaden(o,n){const q=staatNeu(),z=(v,d)=>Number.isFinite(+v)?+v:d;for(const w of['reg','art'])q[w]=typeof o[w]=='string'&&Object.hasOwn(LEHRE[w],o[w])?o[w]:null;q.satz=[0,1,2,3,4].includes(o.satz)?o.satz:2;q.zuf=Math.max(0,Math.min(100,z(o.zuf,62)));q.umb=Math.min(z(o.umb,0),n.t+90);if(o.wahl)for(const w in q.wahl)q.wahl[w]=+!!o.wahl[w];Object.assign(n,q)}
