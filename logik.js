// Spieldaten und Simulation, ohne Anzeige
const N=704,M=192,OF=(N-M)/2,FELS=t=>t==3||t==4||t==5||t==7||t==10,NASS=t=>t==2||t==11,ZU=t=>NASS(t)||FELS(t),BAUM=t=>t==1||t==8||t==9,WIESE=t=>t==0||t==6||BAUM(t),ERAS=['Steinzeit','Antike','Mittelalter','Industriezeit','Moderne'];
const G={holz:'Holz',stein:'Stein',nahrung:'Nahrung',felle:'Felle',lehm:'Lehm',ziegel:'Ziegel',keramik:'Keramik',korn:'Korn',brot:'Brot',wolle:'Wolle',tuch:'Tuch',bier:'Bier',erz:'Erz',werkzeug:'Werkzeug',kohle:'Kohle',stahl:'Stahl',konserven:'Konserven',elektronik:'Elektronik',wein:'Wein',gewuerz:'Gewürze',kaffee:'Kaffee',kupfer:'Kupfer',golderz:'Golderz'};
// glaube Glaube/min, coin Gold je Durchgang, n Größe, e Epoche, k Kosten, j Arbeiter, u Unterhalt/min, out/in/t Produktion, site [Gelände, Radius, Bedarf], r Wirkradius, tech nötige Forschung
const B={
haus:{name:'Wohnhaus',cat:'wohnen',n:2,e:0,k:{holz:4,gold:5},j:0,u:0,d:'Wächst von selbst zur nächsten Stufe, sobald die Bewohner alles bekommen, was sie brauchen.'},
weg:{name:'Weg',cat:'wohnen',n:1,e:0,k:{gold:1},j:0,u:0,d:'Jedes Gebäude braucht einen Weg zum Zentrum oder zu einem Nebenzentrum. Ziehst du ihn gerade übers Wasser, entsteht eine Brücke.'},
neben:{name:'Nebenzentrum',cat:'wohnen',n:3,e:1,k:{holz:40,stein:30,gold:250},j:4,u:8,r:10,cap:40,d:'Gründet einen Stadtteil mit eigenem Wegenetz, Lager, Markt und Brunnen. Mindestens 24 Felder Abstand zum nächsten Zentrum.'},
lager:{name:'Lagerhaus',cat:'wohnen',n:2,e:0,k:{holz:15,stein:5,gold:20},j:1,u:2,cap:40,tech:'vorrat',d:'+40 Lagerplatz je Ware. Träger liefern immer zum nächsten Lager, kurze Wege bringen mehr Ertrag.'},
halt:{name:'Haltestelle',cat:'verkehr',n:2,e:3,k:{ziegel:15,stahl:8,gold:400},j:2,u:4,tech:'bahn',d:'Hier halten Züge. Mit zwei Haltestellen kannst du eine Bahnstrecke bauen. Braucht einen Weg.'},
bahnhof:{name:'Bahnhof',cat:'verkehr',n:4,e:3,k:{ziegel:50,stahl:30,gold:1600},j:10,u:20,cap:160,tech:'bahn',d:'Großes Lager mit +160 Platz je Ware. Auch hier können Bahnstrecken beginnen.'},
holz:{name:'Holzfäller',cat:'rohstoff',n:2,e:0,k:{holz:3,gold:15},j:2,u:1,out:'holz',t:8,site:['189',4,14],d:'Braucht Wald in der Nähe.'},
stein:{name:'Steinbruch',cat:'rohstoff',n:2,e:0,k:{holz:10,gold:25},j:3,u:2,out:'stein',t:11,site:[[3,4,5,7,10],4,8],tech:'stein',d:'Gehört an den Fuß eines Berges.'},
lehm:{name:'Lehmgrube',cat:'rohstoff',n:2,e:1,k:{holz:10,gold:40},j:3,u:2,out:'lehm',t:6,site:[[2,11],4,8],tech:'toepfern',d:'Braucht Wasser in der Nähe.'},
erz:{name:'Erzmine',cat:'rohstoff',n:2,e:2,k:{holz:25,ziegel:10,gold:225},j:6,u:6,out:'erz',t:9,site:['4',4,4],tech:'bergbau',d:'Gehört an einen Berg mit Eisenerz (rostrote Felsen am Fuß).'},
kohle:{name:'Kohlemine',cat:'rohstoff',n:2,e:3,k:{ziegel:20,werkzeug:10,gold:600},j:8,u:8,out:'kohle',t:5,site:['5',4,4],tech:'kohle',d:'Gehört an einen Berg mit Kohle (schwarze Felsen am Fuß).'},
goldmine:{name:'Goldmine',cat:'rohstoff',n:2,e:2,k:{holz:25,ziegel:15,gold:250},j:6,u:6,out:'golderz',t:9,site:[[10],4,4],tech:'muenze',d:'Gehört an einen Berg mit Goldadern (goldgelbe Felsen am Fuß).'},
sammler:{name:'Sammler',cat:'nahrung',n:2,e:0,k:{holz:5,gold:15},j:2,u:1,out:'nahrung',t:10,site:['1689',4,12],d:'Sammelt Beeren in Wald und auf Blumenwiesen.'},
fischer:{name:'Fischer',cat:'nahrung',n:2,e:0,k:{holz:8,gold:20},j:2,u:1,out:'nahrung',t:7,site:[[2,11],3,10],tech:'fisch',d:'Braucht Wasser in der Nähe.'},
farm:{name:'Kornfarm',cat:'nahrung',n:3,e:1,k:{holz:10,stein:5,gold:40},j:4,u:3,out:'korn',t:5,site:['6',4,14],tech:'acker',d:'Bringt nur auf Blumenwiesen vollen Ertrag.'},
baecker:{name:'Bäckerei',cat:'nahrung',n:2,e:1,k:{holz:12,stein:10,gold:50},j:3,u:3,in:{korn:1},out:'brot',t:5,tech:'acker',d:'Backt Brot aus Korn.'},
muehle:{name:'Wassermühle',cat:'nahrung',n:2,e:1,k:{holz:25,stein:15,gold:120},j:2,u:3,r:16,fluss:1,tech:'rad',d:'Muss direkt am Fluss stehen. Bäckereien, Brauereien und Kornfarmen im Umkreis schaffen 35 % mehr, im Winter nur 15 %.'},
brauer:{name:'Brauerei',cat:'nahrung',n:2,e:2,k:{ziegel:15,holz:15,gold:180},j:4,u:5,in:{korn:1},out:'bier',t:6,tech:'brauen',d:'Braut Bier aus Korn.'},
konserve:{name:'Konservenfabrik',cat:'nahrung',n:2,e:3,k:{ziegel:30,stahl:10,gold:800},j:10,u:12,in:{nahrung:2,stahl:.25},out:'konserven',t:4,watt:6,tech:'konserv',d:'Verarbeitet Nahrung und Stahl. Braucht Strom.'},
jaeger:{name:'Jäger',cat:'handwerk',n:2,e:0,k:{holz:8,gold:20},j:2,u:1,out:'felle',t:14,site:['1',5,16],tech:'jagd',d:'Liefert Felle. Braucht Wald in der Nähe.'},
toepfer:{name:'Töpferei',cat:'handwerk',n:2,e:1,k:{holz:12,stein:12,gold:60},j:3,u:3,in:{lehm:1},out:'keramik',t:9,tech:'toepfern',d:'Brennt Keramik aus Lehm.'},
ziegel:{name:'Ziegelei',cat:'handwerk',n:2,e:1,k:{holz:12,stein:15,gold:60},j:4,u:3,in:{lehm:1,holz:.5},out:"ziegel",t:5,tech:'ziegel',d:'Brennt Ziegel aus Lehm und Holz. Das Baumaterial der nächsten Epochen.'},
schaf:{name:'Schafweide',cat:'handwerk',n:3,e:2,k:{holz:15,gold:90},j:2,u:3,out:'wolle',t:8,tech:'weben',d:'Liefert Wolle.'},
weber:{name:'Weberei',cat:'handwerk',n:2,e:2,k:{ziegel:15,holz:15,gold:180},j:5,u:5,in:{wolle:1},out:'tuch',t:8,tech:'weben',d:'Webt Tuch aus Wolle.'},
schmied:{name:'Schmiede',cat:'handwerk',n:2,e:2,k:{ziegel:20,stein:15,gold:270},j:5,u:6,in:{erz:1,holz:1},out:'werkzeug',t:9,tech:'bergbau',d:'Schmiedet Werkzeug aus Erz und Holz.'},
stahl:{name:'Stahlwerk',cat:'handwerk',n:3,e:3,k:{ziegel:40,werkzeug:20,gold:1000},j:14,u:16,in:{erz:1,kohle:1},out:'stahl',t:6,tech:'stahl',d:'Kocht Stahl aus Erz und Kohle.'},
elektro:{name:'Elektronikwerk',cat:'handwerk',n:3,e:4,k:{ziegel:40,stahl:30,gold:2000},j:16,u:24,in:{stahl:.5,kupfer:.25},out:'elektronik',t:6,watt:12,tech:'elektro',d:'Baut Elektronik aus Stahl und Kupfer. Kupfer kommt per Schiff oder aus dem Kontor. Braucht viel Strom.'},
muenze:{name:'Münzprägerei',cat:'handwerk',n:2,e:2,k:{ziegel:25,stein:20,gold:300},j:4,u:5,in:{golderz:1},coin:12,t:9,tech:'muenze',d:'Prägt aus jedem Golderz 12 Gold.'},
schrein:{name:'Schrein',cat:'stadt',n:1,e:0,k:{holz:4,stein:4,gold:10},j:0,u:1,r:6,glaube:1,tech:'ahnen',d:'Erster Ort des Glaubens: +1 Glaube je Minute und Segen im Umkreis.'},
markt:{name:'Marktplatz',cat:'wohnen',n:3,e:1,k:{holz:20,stein:12,gold:80},j:4,u:4,tech:'markt',d:'Hier kaufen Bürger ein und tragen die Waren nach Hause. Der Weg zum Markt darf höchstens 26 Felder lang sein.'},
kloster:{name:'Kloster',cat:'stadt',n:3,e:2,k:{ziegel:30,stein:40,gold:400},j:6,u:8,r:12,glaube:6,sci:6,tech:'kloster',d:'Ersetzt im Umkreis den Tempel. +6 Glaube und +6 Wissen je Minute.'},
feuer:{name:'Feuerstelle',cat:'stadt',n:1,e:0,k:{holz:6,gold:5},j:0,u:1,r:7,tech:'feuer',d:'Wärme und Gemeinschaft für Hütten im Umkreis.'},
brunnen:{name:'Brunnen',cat:'stadt',n:1,e:1,k:{stein:10,gold:30},j:0,u:2,r:7,tech:'wasser',d:'Trinkwasser im Umkreis, ersetzt dort die Feuerstelle. Schützt dort auch vor Feuer.'},
tempel:{name:'Tempel',cat:'stadt',n:3,e:1,k:{ziegel:20,stein:20,gold:150},j:4,u:8,r:11,glaube:4,tech:'tempel',d:'Versorgt die Bürger im Umkreis. +4 Glaube je Minute.'},
biblio:{name:'Bibliothek',cat:'stadt',n:2,e:1,k:{ziegel:20,holz:20,gold:150},j:4,u:8,sci:9,tech:'schrift',d:'+9 Wissen je Minute.'},
kontor:{name:'Handelskontor',cat:'stadt',n:2,e:1,k:{holz:30,ziegel:10,gold:120},j:4,u:5,tech:'handel',d:'Öffnet den Handel: Waren kaufen und verkaufen.'},
schule:{name:'Schule',cat:'stadt',n:2,e:2,k:{ziegel:30,holz:20,gold:375},j:6,u:12,r:10,sci:8,tech:'schule',d:'Bildung im Umkreis und +8 Wissen je Minute.'},
wache:{name:'Wachturm',cat:'stadt',n:1,e:2,k:{stein:20,ziegel:10,gold:180},j:3,u:5,r:13,tech:'wache',d:'Verhindert Brände in großem Umkreis.'},
dom:{name:'Kathedrale',cat:'stadt',n:4,e:2,k:{stein:120,ziegel:100,werkzeug:20,gold:3000},j:12,u:20,sci:15,glaube:8,max:1,tech:'gotik',d:'Wunder: +15 % Steuern in der ganzen Stadt +15 Wissen und +8 Glaube je Minute.'},
hospital:{name:'Krankenhaus',cat:'stadt',n:3,e:3,k:{ziegel:50,stahl:10,gold:1200},j:14,u:24,r:13,tech:'medizin',d:'Medizin für alle im Umkreis.'},
uni:{name:'Universität',cat:'stadt',n:3,e:4,k:{ziegel:80,stahl:30,gold:3000},j:18,u:34,sci:70,watt:8,tech:'uni',d:'+70 Wissen je Minute. Braucht Strom.'},
park:{name:'Stadtpark',cat:'stadt',n:2,e:4,k:{holz:20,gold:800},j:1,u:8,r:10,tech:'park',d:'Grün und Erholung im Umkreis.'},
dampf:{name:'Dampfkraftwerk',cat:'energie',n:3,e:3,k:{ziegel:40,werkzeug:20,gold:1000},j:10,u:14,in:{kohle:1},t:9,power:60,tech:'dampf',d:'Liefert 60 kW, solange Kohle da ist.'},
wind:{name:'Windrad',cat:'energie',n:1,e:4,k:{stahl:12,gold:900},j:0,u:6,power:25,tech:'wind',d:'Liefert 25 kW ohne Brennstoff.'},
wasser:{name:'Wasserkraftwerk',cat:'energie',n:3,e:4,k:{ziegel:40,stahl:25,gold:1900},j:2,u:8,power:80,fluss:1,tech:'wasserkraft',d:'Muss direkt am Fluss stehen, mit 12 Feldern Abstand zum nächsten. Liefert 80 kW, im Frühling mehr, im Winter weniger.'},
solar:{name:'Solarpark',cat:'energie',n:3,e:4,k:{stahl:20,gold:1400},j:1,u:6,power:55,tech:'solar',d:'Liefert 55 kW ohne Brennstoff.'},
fusion:{name:'Fusionskraftwerk',cat:'energie',n:4,e:4,k:{stahl:200,elektronik:120,ziegel:150,gold:24000},j:30,u:0,power:600,max:1,tech:'fusion',d:'Das große Ziel: Energie der Sterne für deine Stadt. 600 kW.'},
kaserne:{name:'Kaserne',cat:'militaer',n:3,e:1,k:{holz:30,stein:40,gold:300},j:3,u:6,tech:'krieg',d:'Bildet Soldaten aus und bietet Platz für 20 von ihnen.'},
deich:{name:'Deich',cat:'stadt',n:1,e:1,k:{stein:1,gold:2},j:0,u:0,d:'Hält Hochwasser ab. Am Flussufer entlang ziehen, über Wegen entsteht ein Deichtor. Gebäude direkt am Wasser lassen sich nicht schützen.'},
denkmal:{name:'Denkmal',cat:'stadt',n:2,e:2,k:{stein:40,ziegel:15,gold:400},j:0,u:4,r:10,d:'Schmückt die Stadt. Häuser im Umkreis zahlen 10 % mehr Steuern.'},
turm:{name:'Leuchtturm',cat:'verkehr',n:2,e:1,k:{holz:20,stein:35,gold:220},j:2,u:4,r:48,kuest:1,tech:'seefahrt',d:'Muss am offenen Meer stehen, auch in Kolonien. Schiffe im Umkreis kommen sicher durch jeden Sturm.'},
flusshafen:{name:'Flusshafen',cat:'verkehr',n:2,e:1,k:{holz:30,stein:10,gold:150},j:3,u:4,r:10,cap:40,fluss:1,tech:'seefahrt',d:'Muss direkt am Fluss stehen. Lastkähne fahren zum nächsten Hafen am selben Wasser. So ist das Hinterland auch ohne Straße an die Stadt angeschlossen, und Betriebe im Umkreis schaffen 15 % mehr.'},
hafen:{name:'Hafen',cat:'see',n:2,e:1,k:{holz:25,stein:10,gold:120},j:3,u:4,sea:1,tech:'seefahrt',d:'Hier baust du Schiffe. Muss an der Küste zum offenen Meer stehen.'},
wein:{name:'Weingut',cat:'see',n:3,e:1,k:{holz:15,gold:80},j:4,u:4,out:'wein',t:7,isl:'wein',tech:'seefahrt',d:'Gedeiht nur auf Weininseln und in Rebmark. Wein ist ein Genuss für Bürger.'},
gewuerz:{name:'Gewürzgarten',cat:'see',n:3,e:2,k:{holz:20,gold:200},j:4,u:6,out:'gewuerz',t:7,isl:'gewuerz',tech:'gewuerz',d:'Gedeiht nur auf Gewürzinseln und in Sundara. Ein Genuss für Handwerker.'},
kaffee:{name:'Kaffeeplantage',cat:'see',n:3,e:3,k:{holz:20,ziegel:10,gold:600},j:6,u:10,out:'kaffee',t:6,isl:'kaffee',tech:'kaffee',d:'Gedeiht nur auf Kaffeeinseln und in Sundara. Ein Genuss für Städter.'},
kupfer:{name:'Kupfermine',cat:'see',n:2,e:4,k:{ziegel:20,stahl:10,gold:900},j:8,u:12,out:'kupfer',t:6,site:['7',4,4],tech:'kupfer',d:'Gehört an einen Berg mit Kupfer (grüne Felsen). Den gibt es auf Kupferinseln und in Nordheim.'},
posten:{name:'Außenposten',n:2,e:0,k:{},j:0,u:0,d:'Lager der Kolonie. Schiffe holen die Waren hier ab.'},
zentrum:{name:'Zentrum',n:3,e:0,k:{},j:0,u:0,r:0}
};
const LV=[null,
{name:'Sippe',cap:4,e:0,tax:.5,need:{nahrung:.1},sv:[]},
{name:'Dorfleute',cap:8,e:0,tax:.75,need:{nahrung:.1,felle:.035},sv:['feuer']},
{name:'Bürger',cap:14,e:1,tax:.8,need:{nahrung:.06,brot:.07,keramik:.03},sv:['brunnen','tempel','markt']},
{name:'Handwerker',cap:22,e:2,tax:.9,need:{nahrung:.04,brot:.06,bier:.04,tuch:.03},sv:['brunnen','tempel','schule','markt']},
{name:'Städter',cap:32,e:3,tax:1.1,need:{brot:.05,bier:.03,konserven:.05,werkzeug:.012},sv:['brunnen','schule','hospital','markt']},
{name:'Moderne',cap:46,e:4,tax:1.4,need:{brot:.04,konserven:.05,elektronik:.014},sv:['schule','hospital','park','markt'],watt:3}];
const T={
jagd:[0,8,'Jagd','Jäger: Felle für warme Kleidung'],feuer:[0,10,'Feuer','Feuerstelle: Hütten wachsen zu Dorfhäusern'],stein:[0,14,'Steinbearbeitung','Steinbruch'],fisch:[0,14,'Fischfang','Fischer: Nahrung vom Wasser'],ahnen:[0,12,'Ahnenkult','Schrein: Religion und Glaube'],vorrat:[0,18,'Vorratshaltung','Lagerhaus'],
acker:[1,45,'Ackerbau','Kornfarm und Bäckerei'],toepfern:[1,45,'Töpferei','Lehmgrube und Töpferei'],ziegel:[1,50,'Ziegelbrand','Ziegelei'],markt:[1,40,'Marktrecht','Marktplatz: Bürger gehen einkaufen'],wasser:[1,40,'Wasserbau','Brunnen'],tempel:[1,60,'Götterkult','Tempel'],schrift:[1,60,'Schrift','Bibliothek'],handel:[1,60,'Handel','Handelskontor'],krieg:[1,80,'Kriegskunst','Kaserne, Soldaten und Kriegsschiffe gegen Piraten'],rad:[1,55,'Das Rad','Wassermühle und Schubkarren: Träger 40 % schneller'],seefahrt:[1,70,'Seefahrt','Hafen, Schiffe, ferne Inseln und Weingut'],
bergbau:[2,150,'Bergbau','Erzmine und Schmiede'],weben:[2,130,'Webkunst','Schafweide und Weberei'],brauen:[2,130,'Braukunst','Brauerei'],schule:[2,150,'Schulwesen','Schule'],wache:[2,100,'Stadtwache','Wachturm gegen Brände'],pferd:[2,130,'Pferdezucht','Pferdewagen: schneller und doppelte Ladung'],muenze:[2,170,'Münzrecht','Goldmine und Münzprägerei'],kloster:[2,180,'Klosterwesen','Kloster'],felder:[2,140,'Dreifelderwirtschaft','Kornfarmen +30 %'],druck:[2,200,'Buchdruck','Wissen +25 %'],gotik:[2,220,'Gotik','Kathedrale'],gewuerz:[2,170,'Gewürzhandel','Gewürzgarten auf der Gewürzinsel'],
kohle:[3,300,'Kohleabbau','Kohlemine'],stahl:[3,340,'Stahlkocherei','Stahlwerk'],dampf:[3,340,'Dampfkraft','Dampfkraftwerk: der erste Strom'],konserv:[3,340,'Konservierung','Konservenfabrik'],medizin:[3,360,'Medizin','Krankenhaus'],bahn:[3,400,'Eisenbahn','Bahnhof, Haltestellen und Züge, Träger 30 % schneller'],kaffee:[3,360,'Kaffeeanbau','Kaffeeplantage auf der Kaffeeinsel'],band:[3,460,'Fließband','Handwerk und Fabriken +30 %'],
wind:[4,600,'Windkraft','Windrad'],wasserkraft:[4,620,'Wasserkraft','Wasserkraftwerk am Fluss'],solar:[4,650,'Photovoltaik','Solarpark'],elektro:[4,700,'Mikroelektronik','Elektronikwerk'],park:[4,500,'Stadtgrün','Stadtpark'],uni:[4,700,'Hochschulen','Universität'],kupfer:[4,550,'Kupferbergbau','Kupfermine auf der Kupferinsel'],fusion:[4,2200,'Kernfusion','Fusionskraftwerk: das letzte Wunder']};
const ADV=[null,{pop:40,tech:4,k:{holz:30,stein:25,felle:10}},{pop:150,tech:6,k:{ziegel:50,stein:40,keramik:25,gold:500}},{pop:380,tech:6,k:{ziegel:90,werkzeug:40,tuch:30,gold:2000}},{pop:800,tech:6,k:{stahl:80,ziegel:120,konserven:40,gold:5000}}];
const IDEA=[null,
{handel:['Handelsreich','Steuern +20 %'],bau:['Baumeister','Bauen kostet 20 % weniger Material'],philo:['Philosophenschule','Wissen +30 %']},
{zunft:['Zünfte','Handwerk +20 %'],kloster:['Klöster','Wirkradius aller Stadtgebäude +2'],fern:['Fernhandel','Bessere Preise im Kontor']},
{fabrik:['Fabrikherren','Handwerk und Rohstoffe +20 %'],recht:['Arbeiterrechte','Mehr Bewohner gehen arbeiten'],bank:['Großbanken','Steuern +25 %']},
{gruen:['Grüne Energie','Kraftwerke liefern +30 %'],offen:['Offenes Wissen','Wissen +40 %'],robo:['Automatisierung','Betriebe brauchen 30 % weniger Arbeiter']}];
const PRICE={holz:4,stein:5,nahrung:4,felle:8,lehm:4,ziegel:10,keramik:12,korn:4,brot:9,wolle:7,tuch:18,bier:12,erz:9,werkzeug:28,kohle:8,stahl:34,konserven:22,elektronik:80,wein:22,gewuerz:34,kaffee:44,kupfer:22,golderz:14};
// Genusswaren: Haus zahlt je belieferter Ware 12 % mehr Steuern
const LUX={wein:3,gewuerz:4,kaffee:5};
const GOAL=[
['Baue einen Holzfäller an den Waldrand und verbinde ihn per Weg mit dem Zentrum',()=>cnt('holz',1)>=1,40],
['Baue 4 Wohnhäuser am Weg',()=>cnt('haus')>=4,40],
['Baue einen Sammler, damit niemand hungert',()=>cnt('sammler',1)>=1,40],
['Erforsche Feuer und Jagd',()=>S.techs.feuer&&S.techs.jagd,50],
['Baue Feuerstelle und Jäger, damit Hütten aufsteigen',()=>S.b.some(b=>b.k=='haus'&&b.lv>=2),80],
['Erreiche 40 Einwohner',()=>S.pop>=40,80],
['Führe dein Volk in die Antike (Knopf „Epoche“)',()=>S.era>=1,150],
['Versorge die Stadt mit Brot: Kornfarm und Bäckerei',()=>S.stock.brot>=5,120],
['Baue eine Ziegelei',()=>cnt('ziegel',1)>=1,120],
['Baue einen Marktplatz, dort kaufen deine Bürger ein',()=>cnt('markt',1)>=1,150],
['Baue einen Schrein oder Tempel und wähle eine Religion',()=>!!S.rel,150],
['Lass Bürger einziehen (Brot, Keramik, Brunnen, Tempel, Markt)',()=>S.b.some(b=>b.k=='haus'&&b.lv>=3),200],
['Erreiche 150 Einwohner',()=>S.pop>=150,250],
['Führe dein Volk ins Mittelalter',()=>S.era>=2,400],
['Erforsche die Seefahrt und baue einen Hafen an der Küste',()=>cnt('hafen',1)>=1,250],
['Baue ein Schiff und erkunde eine Insel (Seekarte)',()=>S.isl.some(i=>i.st>0),300],
['Gründe eine Kolonie auf einer anderen Insel',()=>S.isl.some(i=>i.st>1),400],
['Gründe eine Siedlung auf einer der großen Inseln (Seekarte)',()=>S.isl.some(i=>i.gr&&!i.pi&&i.st>1),800],
['Gründe einen Stadtteil: Baue ein Nebenzentrum weit draußen auf der Insel',()=>cnt('neben')>=1,500],
['Schmiede 20 Werkzeuge',()=>S.stock.werkzeug>=20,300],
['Lass Handwerker einziehen (Bier, Tuch, Schule)',()=>S.b.some(b=>b.k=='haus'&&b.lv>=4),400],
['Erreiche 380 Einwohner',()=>S.pop>=380,500],
['Führe dein Volk in die Industriezeit',()=>S.era>=3,1000],
['Bring Strom in die Stadt: Dampfkraftwerk',()=>S.gen>0,800],
['Nimm die Pirateninsel ein (Kaserne und Kriegsschiffe)',()=>S.pau||S.pir&&S.pir.aus,1500],
['Erreiche 800 Einwohner',()=>S.pop>=800,1000],
['Führe dein Volk in die Moderne',()=>S.era>=4,2000],
['Fertige 30 Elektronik',()=>S.stock.elektronik>=30,2000],
['Baue das Fusionskraftwerk',()=>S.won,5000]];

let RL,SEA,ISL,BT,MF,MX,S,BM,RD,CON,DF,NX,EFF={},dirty=true,EV=[];const id=(x,y)=>y*N+x,inM=(x,y)=>x>=0&&y>=0&&x<N&&y<N;
const say=(m,t='')=>EV.push([m,t]);
const cnt=(k,c)=>S.b.filter(b=>b.k==k&&(!c||b.con)).length,has=t=>!!S.techs[t],idea=i=>S.ideas.includes(i);
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function noise(r,f){const N=M,Q=[];for(let i=0;i<(f+2)*(f+2);i++)Q.push(r());return(x,y)=>{x=x/N*f;y=y/N*f;const i=x|0,j=y|0;let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);const a=(p,q)=>Q[q*(f+2)+p];return(a(i,j)*(1-u)+a(i+1,j)*u)*(1-v)+(a(i,j+1)*(1-u)+a(i+1,j+1)*u)*v}}
// Gelände: 0 Gras, 1 Wald, 2 Wasser, 3 Fels, 4 Erz, 5 Kohle, 6 Blumenwiese
// Ein Berg belegt n x n Felder. g: Rohstoffe, die reihum in den Seiten stecken
function berg(t,r,out,x,y,n,g){x=Math.round(x-n/2);y=Math.round(y-n/2);for(let j=-3;j<n+3;j++)for(let i=-3;i<n+3;i++){const X=x+i,Y=y+j;if(!inM(X,Y))continue;const o=id(X,Y),w=Math.floor((Math.atan2(j-n/2+.5,i-n/2+.5)/6.2832+1)*g.length+.1)%g.length;if(i>=0&&j>=0&&i<n&&j<n)t[o]=g[w];else{if(t[o]==2)t[o]=0;if(i>-3&&j>-3&&i<n+2&&j<n+2&&!FELS(t[o])&&r()<.16)t[o]=g[w]}}out.push({x,y,n,v:r()<.5?0:1})}
function heimat(seed,t,bg){const C=N/2,r=rng(seed),a=noise(r,13),b=noise(r,31),f=noise(r,22),f2=noise(r,48),m=noise(r,18);
  for(let y=0;y<M;y++)for(let x=0;x<M;x++){const d=Math.hypot(x-M/2+.5,y-M/2+.5)/(M/2),h=a(x,y)*.6+b(x,y)*.4+.46-Math.pow(d,3.2)*.95;let v=0;if(h<.36||!x||!y||x>M-2||y>M-2)v=2;else if(f(x,y)*.65+f2(x,y)*.35>.57)v=1;else if(m(x,y)>.56)v=6;t[id(x+OF,y+OF)]=v}
  const blob=(cx,cy,R,v)=>{for(let y=-7;y<8;y++)for(let x=-7;x<8;x++)if(Math.hypot(x,y)+(r()-.5)*1.4<R)t[id(Math.round(cx+x),Math.round(cy+y))]=v},A=r()*6.28,at=(k,R)=>[C+Math.cos(A+k*1.047)*R,C+Math.sin(A+k*1.047)*R];
  blob(C,C,7.6,0);let p=at(0,10);blob(...p,3.8,1);p=at(3,10.5);blob(...p,3.6,1);p=at(2,11.5);blob(...p,3.4,2);p=at(4,12);blob(...p,5,6);p=at(5,12.5);blob(...p,4,6);
  // Gebirge: ein kleiner Steinberg nah am Dorf, dahinter zwei Ketten
  p=at(1,14.5);berg(t,r,bg,...p,6,[3]);p=at(.55,29);berg(t,r,bg,...p,10,[4,3,5,4,3]);p=at(1.0,31.5);berg(t,r,bg,...p,8,[5,4,3]);p=at(3.45,28);berg(t,r,bg,...p,10,[5,3,10,5]);p=at(3.05,31);berg(t,r,bg,...p,6,[10,3]);
  // weit draußen: noch ein Hochgebirge und einzelne Gipfel
  p=at(1.9,45);berg(t,r,bg,...p,10,[4,10,3,4]);p=at(2.15,47);berg(t,r,bg,...p,8,[3,4]);p=at(4.75,44);berg(t,r,bg,...p,10,[5,3,4]);p=at(4.5,46.5);berg(t,r,bg,...p,8,[5,10,3]);p=at(5.7,40);berg(t,r,bg,...p,6,[3]);p=at(4.2,24);blob(...p,3.6,2);p=at(1.75,28);blob(...p,3.2,2);
  // Hinterland: hohe Berge und große Seen
  for(const[k,R,n,g]of[[.85,66,10,[5,4,3]],[1.05,69,8,[4,3]],[2.85,66,10,[3,10,4]],[3.02,69,6,[10,3]],[3.9,64,8,[3,5]],[5.15,66,10,[4,3,5]],[5.32,70,8,[3,10]],[.1,62,8,[3,4]],[2.3,74,6,[3]],[4.6,72,6,[5,3]]]){p=at(k,R);berg(t,r,bg,...p,n,g)}
  for(const[k,R,q]of[[.45,52,5.4],[2.5,56,6],[4.1,50,4.6],[5.6,55,5.6],[3.4,60,4.2],[1.45,58,5]]){p=at(k,R);blob(...p,q,2);blob(p[0]+q*.8,p[1]+q*.5,q*.7,2)}}
const INSEL={wein:['Rebenau','Wein',1],gewuerz:['Zimtland','Gewürze',2],kaffee:['Mokkara','Kaffee',3],kupfer:['Grünspan','Kupfer',4],gold:['Goldhorn','Gold und Stein',2],acker:['Ährenau','Fruchtbare Wiesen',1],tann:['Tannwall','Dichter Wald',1],eisen:['Eisenfels','Eisen und Kohle',2],
reb:['Rebmark','Großes, mildes Land mit Wein und Wiesen',1,['wein']],sund:['Sundara','Großes, warmes Land für Gewürze und Kaffee',1,['gewuerz','kaffee']],nord:['Nordheim','Großes Bergland mit Kupfer, Eisen, Kohle und Gold',1,[]],pirat:['Totenkopfinsel','Unterschlupf der Piraten',1,['wein','gewuerz']]};
const mische=(k,r)=>{for(let i=k.length-1;i>0;i--){const j=r()*(i+1)|0;[k[i],k[j]]=[k[j],k[i]]}return k};
// Zwanzig Inseln: vier große, vier mittlere, zwölf kleine rundherum
const NAMEN={wein:['Traubenfels','Muskatau','Rieslund'],gewuerz:['Safranera','Pfefferkap','Nelkenruh'],kaffee:['Arabika','Bohnenbucht','Röstwald'],kupfer:['Kupferkap','Rotgrund','Malachit'],gold:['Goldsand','Nuggetau','Schimmerkap'],acker:['Weizenruh','Halmland','Erntewerder'],tann:['Kiefernau','Harzwerder','Fichtenkap'],eisen:['Rostfels','Hammerkap','Erzwerder'],reb:[],sund:[],nord:[],pirat:[]};
const iName=I=>{const k=S.isl.filter(q=>q.g==I.g).indexOf(I);return k<1?INSEL[I.g][0]:NAMEN[I.g]?.[k-1]||INSEL[I.g][0]+' '+(k+1)};
function inseln(seed){const r=rng(seed^0x5bd1e995),A=['wein','gewuerz','kaffee','kupfer'],E=['gold','acker','tann','eisen'],g=mische([...A],r),k=mische([...E],r),z=mische([...A,...A,...E],r),j=(v,w)=>Math.round(N/2+v+(r()-.5)*w),e=116,m=140,a=70,b=170,q=171,I=(l,R,dR,g,w)=>l.map(([x,y],i)=>({x:j(x,w),y:j(y,w),R:R+r()*dR,g:g[i],st:0}));
  return[...I([[-e,-e],[e,-e],[-e,e],[e,e]],38,3,g,4),...I([[0,-m],[-m,0],[m,0],[0,m]],25,2,k,5),...I([[-q,-q],[q,-q],[-q,q],[q,q],[-a,-b],[a,-b],[-a,b],[a,b],[-b,-a],[-b,a],[b,-a],[b,a]],14.5,1.5,z,3)]}
const BEWUCHS={wein:w=>w>.6?9:w<.44?6:0,gewuerz:w=>w>.52?8:w<.33?6:0,kaffee:w=>w>.47?8:w<.3?6:0,kupfer:w=>w>.56?1:0,gold:w=>w>.6?1:0,acker:w=>w>.7?1:w<.58?6:0,tann:w=>w>.36?1:0,eisen:w=>w>.6?1:0,reb:w=>w>.62?9:w>.55?1:w<.42?6:0,sund:w=>w>.56?8:w<.40?6:0,nord:w=>w>.54?1:w<.34?6:0,pirat:w=>w>.54?8:w<.32?6:0};
const GEB={wein:[[8,[3]],[6,[3,4]]],gewuerz:[[10,[3,10]],[6,[3]]],kaffee:[[10,[3,4]],[8,[3,5]]],kupfer:[[10,[7,3,7]],[8,[7,3]],[6,[7]]],gold:[[10,[10,3,10]]],acker:[],tann:[[6,[3]]],eisen:[[10,[4,5,3]]],reb:[],sund:[],nord:[],pirat:[]};
function insel(t,seed,I,bg){const r=rng(seed+I.x*131+I.y*17),a=noise(r,20),b=noise(r,42),f=noise(r,26),Q=Math.ceil(I.R+4);for(let y=-Q;y<=Q;y++)for(let x=-Q;x<=Q;x++){const X=I.x+x,Y=I.y+y;if(X<2||Y<2||X>N-3||Y>N-3)continue;const u=(x+Q)*1.5,v=(y+Q)*1.5,d=Math.hypot(x,y)/I.R;if((a(u,v)-.5)*.75+(b(u,v)-.5)*.35+d>.92)continue;t[id(X,Y)]=BEWUCHS[I.g](f(u,v))}
  const w=r()*6.28;GEB[I.g].slice(0,I.R<18?1:9).forEach(([n,g],i)=>berg(t,r,bg,I.x+Math.cos(w+i*2.3)*I.R*(i?.46:.26),I.y+Math.sin(w+i*2.3)*I.R*(i?.46:.26),n,g))}
// Drei große Siedlungsinseln und die Pirateninsel weit draußen
const GROSS=I=>!!(I&&I.gr);
function weltweit(seed){const r=rng(seed^0x3c6ef372),g=mische(['reb','sund','nord'],r),j=()=>Math.round((r()-.5)*4),C=N/2;return[...[[262,0],[-262,0],[0,262]].map(([x,y],i)=>({x:C+x+j(),y:C+y+j(),R:85+Math.round(r()*2),g:g[i],st:0,gr:1})),{x:C+j(),y:C-232+j(),R:40,g:'pirat',st:0,gr:1,pi:1}]}
const GBERG={reb:[[8,[3,4]],[6,[3]],[10,[3,5,4]],[6,[3]]],sund:[[10,[3,10,3]],[8,[3,5]],[6,[3]],[8,[4,3]]],nord:[[10,[7,3,7]],[10,[4,5,3]],[10,[5,3,4]],[8,[10,3]],[8,[7,3]],[6,[3]]],pirat:[[8,[3,10]],[6,[3]]]};
function neuland(seed){const t=new Uint8Array(N*N).fill(2),bg=[],L=weltweit(seed);for(const I of L){const r=rng(seed+I.x*131+I.y*17),a=noise(r,13),b=noise(r,29),f=noise(r,20),f2=noise(r,44),Q=Math.ceil(I.R+3),z=188/(2*Q+1);
    for(let y=-Q;y<=Q;y++)for(let x=-Q;x<=Q;x++){const u=(x+Q)*z,v=(y+Q)*z,d=Math.hypot(x,y)/I.R;if(d>1||a(u,v)*.6+b(u,v)*.4+.46-Math.pow(d,3.2)*.9<.37)continue;t[id(I.x+x,I.y+y)]=BEWUCHS[I.g](f(u,v)*.65+f2(u,v)*.35)}
    const w=r()*6.28,blob=(cx,cy,R,v)=>{for(let y=-7;y<8;y++)for(let x=-7;x<8;x++)if(Math.hypot(x,y)+(r()-.5)*1.4<R){const X=Math.round(cx+x),Y=Math.round(cy+y);if(t[id(X,Y)]!=2||v!=2)t[id(X,Y)]=v}},n=GBERG[I.g].length;
    GBERG[I.g].forEach(([m,g],i)=>{const e=w+i*6.283/n+(r()-.5)*.4,q=I.R*(i%2?.62:.34);berg(t,r,bg,I.x+Math.cos(e)*q,I.y+Math.sin(e)*q,m,g)});
    if(!I.pi)for(const k of[.5,2.4,4.2]){const e=w+k+.3,q=I.R*(.30+.22*r());let ok=1;const X=I.x+Math.cos(e)*q,Y=I.y+Math.sin(e)*q;for(const b of bg)if(Math.hypot(b.x+b.n/2-X,b.y+b.n/2-Y)<b.n/2+8)ok=0;if(ok)blob(X,Y,4+r()*1.6,2)}}
  t.berge=bg;t.fluss=fluesse(t,bg,L,seed+77);t.isl=L;return t}
function anbauen(t,bg,fl,seed){const q=neuland(seed);for(const I of q.isl){const Q=I.R+9;for(let y=-Q;y<=Q;y++)for(let x=-Q;x<=Q;x++)if(Math.hypot(x,y)<Q&&inM(I.x+x,I.y+y))t[id(I.x+x,I.y+y)]=2}for(let o=0;o<N*N;o++)if(q[o]!=2)t[o]=q[o];bg.push(...q.berge);fl.push(...q.fluss);return q.isl}
function genMap(seed){const t=new Uint8Array(N*N).fill(2),bg=[];heimat(seed,t,bg);for(const I of inseln(seed))insel(t,seed,I,bg);eilande(t,seed);t.berge=bg;t.fluss=fluesse(t,bg,inseln(seed),seed);t.neu=anbauen(t,bg,t.fluss,seed);return t}
// ---- Flüsse: aus Bergen und Seen ins Meer. Liste je Fluss: Punkte [x, y, Breite], etwa zwei je Feld. Feld 11 heißt Fluss
// sperr: Felder, die frei bleiben müssen (2 direkt am Haus). quer: Weg oder Gleis, das nur senkrecht gekreuzt werden darf (1 läuft in x, 2 in y, 3 gar nicht)
// alt: Routen (Feldlisten), die bleiben sollen, weil dort schon Fischer oder Lehmgruben stehen
function fluesse(t,berge,isl,seed,sperr,quer,holz,alt){const r=rng(seed+4711),n1=noise(r,20),n2=noise(r,46),aus=[],Meer=new Uint8Array(N*N),FB=new Uint8Array(N*N),SR=new Uint8Array(N*N),C=N/2;{const q=[0];Meer[0]=1;for(let h=0;h<q.length;h++){const x=q[h]%N,y=q[h]/N|0;for(const[a,b]of D4)if(inM(x+a,y+b)){const o=id(x+a,y+b);if(!Meer[o]&&t[o]==2){Meer[o]=1;q.push(o)}}}}
  for(const b of berge)for(let j=0;j<b.n;j++)for(let i=0;i<b.n;i++)if(inM(b.x+i,b.y+j))FB[id(b.x+i,b.y+j)]=1;
  // Seen: Nummer je See, dazu ein Rand von zwei Feldern, den fremde Flüsse meiden
  const seen=[],SN=new Int16Array(N*N).fill(-1);for(let o=0;o<N*N;o++)if(t[o]==2&&!Meer[o]&&SN[o]<0){const q=[o],k=seen.length;SN[o]=k;for(let h=0;h<q.length;h++){const x=q[h]%N,y=q[h]/N|0;for(const[a,b]of D4)if(inM(x+a,y+b)){const p=id(x+a,y+b);if(t[p]==2&&SN[p]<0){SN[p]=k;q.push(p)}}}seen.push(q)}
  for(const q of seen)for(const o of q)for(let j=-2;j<3;j++)for(let i=-2;i<3;i++){const x=o%N+i,y=(o/N|0)+j;if(inM(x,y)&&!SR[id(x,y)])SR[id(x,y)]=SN[o]+1}
  const FN=new Uint8Array(N*N);for(const b of berge)for(let j=-3;j<b.n+3;j++)for(let i=-3;i<b.n+3;i++)if(inM(b.x+i,b.y+j))FN[id(b.x+i,b.y+j)]=1;
  const D8=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]],zu=p=>FB[p]||sperr&&sperr[p];
  const lauf=(s,mitte,see)=>{const D=new Float64Array(N*N).fill(1e9),V=new Int32Array(N*N).fill(-1),H=[],put=(k,d)=>{let i=H.push([d,k])-1;while(i){const p=i-1>>1;if(H[p][0]<=d)break;H[i]=H[p];i=p}H[i]=[d,k]},pop=()=>{const a=H[0],e=H.pop();if(H.length){let i=0;for(;;){let c=2*i+1;if(c>=H.length)break;if(c+1<H.length&&H[c+1][0]<H[c][0])c++;if(H[c][0]>=e[0])break;H[i]=H[c];i=c}H[i]=e}return a};
    D[s]=0;put(s,0);let z=-1;while(H.length){const[d,o]=pop();if(d>D[o])continue;if(d&&(Meer[o]||t[o]==11)){z=o;break}const x=o%N,y=o/N|0,Q=quer?quer[o]:0;for(let k=0;k<8;k++){const X=x+D8[k][0],Y=y+D8[k][1],p=id(X,Y);if(!inM(X,Y)||zu(p)||SR[p]&&SR[p]!=see||mitte&&Math.hypot(X-C,Y-C)<17)continue;const R=quer?quer[p]:0;if(k>3){const a=id(X,y),b=id(x,Y);if(zu(a)||zu(b)||quer&&(Q||R||quer[a]||quer[b]))continue}else{const ax=k<2?1:2;if(R&&(R==3||R==ax)||Q&&Q==ax)continue;if((Q||R)&&V[o]>=0&&o-V[o]!=p-o)continue}
      const u=x*M/N,v=y*M/N,w=n1(u,v)*.65+n2(u,v)*.35,L=k>3?1.414:1,e=d+L*(.25+14*Math.max(0,w-.30)**1.4)*(t[p]==2&&!Meer[p]?.15:1)+(R?3:0)+(FN[p]?2.2:0);if(e<D[p]){D[p]=e;V[p]=o;put(p,e)}}}
    if(z<0)return null;const p=[];for(let o=z;o>=0;o=V[o])p.push(o);return p.reverse()};
  // Aus der groben Feldroute eine weiche Linie mit Schleifen machen
  const bett=(p,quelle,w0,w1,lang)=>{const e=p[p.length-1],insM=Meer[e];let c=p.map(o=>[o%N+.5,(o/N|0)+.5,quer&&quer[o]?1:0]);for(let i=0;i<c.length;i++)if(c[i][2]==1)for(const k of[i-1,i+1])if(c[k]&&!c[k][2])c[k][2]=2;
    if(insM){const a=c[Math.max(0,c.length-5)],z=c[c.length-1],l=Math.hypot(z[0]-a[0],z[1]-a[1])||1;for(let k=1;k<3;k++)c.push([z[0]+(z[0]-a[0])/l*k,z[1]+(z[1]-a[1])/l*k,0])}
    else if(t[e]==11){let b=null,bd=9;for(const f of aus)for(const q of f){const d=Math.hypot(q[0]-c[c.length-1][0],q[1]-c[c.length-1][1]);if(d<bd){bd=d;b=q}}if(b)c.push([b[0],b[1],0])}
    if(quelle)c.unshift([...quelle,0]);
    const glatt=n=>{for(let k=0;k<n;k++)c=c.map((q,i)=>i&&i<c.length-1&&!q[2]?[(c[i-1][0]+2*q[0]+c[i+1][0])/4,(c[i-1][1]+2*q[1]+c[i+1][1])/4,0]:q)};glatt(10);
    // gleichmäßig neu abtasten
    const neu=[c[0]];let rest=.5;for(let i=1;i<c.length;i++){let a=c[i-1];const z=c[i];let l=Math.hypot(z[0]-a[0],z[1]-a[1]);while(l>=rest){const f=rest/l;a=[a[0]+(z[0]-a[0])*f,a[1]+(z[1]-a[1])*f,a[2]&&z[2]?1:0];neu.push(a);l-=rest;rest=.5}rest-=l}neu.push(c[c.length-1]);c=neu;
    // Schleifen: seitlich ausschwingen, wo Platz ist
    const n=c.length,platz=c.map(([x,y,f],i)=>{if(f)return 0;let m=Math.min(2.3,i*.12,(n-1-i)*.14);for(let j=-4;j<=4&&m>0;j++)for(let k=-4;k<=4;k++){const X=(x|0)+k,Y=(y|0)+j;if(!inM(X,Y))continue;const o=id(X,Y);if(FB[o]||sperr&&sperr[o]||quer&&quer[o]||t[o]==2||t[o]==11)m=Math.min(m,Math.max(0,Math.hypot(X+.5-x,Y+.5-y)-2.1))}return m});
    let A=platz.map((v,i)=>{let m=v;for(let k=-6;k<=6;k++)if(platz[i+k]!=null)m=Math.min(m,platz[i+k]+Math.abs(k)*.12);return m});for(let k=0;k<6;k++)A=A.map((v,i)=>((A[i-1]??v)+2*v+(A[i+1]??v))/4);
    let ph=r()*6.28,wl=17+r()*7;const o=c.map((q,i)=>{const a=c[Math.max(0,i-3)],b=c[Math.min(n-1,i+3)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;ph+=6.283/(wl*(1+.35*Math.sin(i*.043+seed)));const s=Math.sin(ph)*A[i];return[q[0]-(b[1]-a[1])/l*s,q[1]+(b[0]-a[0])/l*s,q[2]]});c=o;for(let k=0;k<3;k++)c=c.map((q,i)=>i&&i<n-1&&!q[2]?[(c[i-1][0]+2*q[0]+c[i+1][0])/4,(c[i-1][1]+2*q[1]+c[i+1][1])/4,q[2]]:q);
    const f1=r()*9,f=c.map(([x,y],i)=>{let w=w0+(w1-w0)*Math.min(1,i/lang)**.8;w*=1+.13*Math.sin(i*.21+f1)+.08*Math.sin(i*.47+f1*2);if(insM)w*=1+.8*Math.max(0,1-(n-1-i)/9)**1.5;return[x,y,w]});f.meer=insM;return f};
  const eng=(f,i)=>{const[x,y,w]=f[i],a=f[Math.max(0,i-2)],b=f[Math.min(f.length-1,i+2)],ty=Math.abs(b[1]-a[1])>Math.abs(b[0]-a[0]);let m=w;for(let j=-3;j<=3;j++)for(let k=-3;k<=3;k++){const X=(x|0)+k,Y=(y|0)+j;if(!inM(X,Y))continue;const o=id(X,Y);if(FB[o]&&i>6||sperr&&sperr[o]==2||quer&&quer[o]&&quer[o]!=(ty?1:2))m=Math.min(m,Math.max(.62,2*(Math.hypot(X+.5-x,Y+.5-y)-.66)))}return m};
  const felder=f=>{for(const[x,y,w]of f)for(let j=-3;j<=3;j++)for(let k=-3;k<=3;k++){const X=(x|0)+k,Y=(y|0)+j;if(!inM(X,Y))continue;const o=id(X,Y);if(t[o]==2||FB[o]||sperr&&sperr[o]||quer&&quer[o]==3)continue;if(Math.hypot(X+.5-x,Y+.5-y)<=Math.max(.52,w/2-.1))t[o]=11}};
  const lege=(p,quelle,w0,w1,lang)=>{const e=p[p.length-1],zuf=t[e]==11,f=bett(p,quelle,w0,w1,lang);for(let i=0;i<f.length;i++)f[i][2]=eng(f,i);for(let k=0;k<4;k++)f.forEach((q,i)=>{if(i&&i<f.length-1)q[2]=Math.min(q[2],(f[i-1][2]+f[i+1][2])/2+.12)});
    // Zufluss: ab hier führt der Hauptfluss mehr Wasser, und der Zufluss ist nicht breiter als er
    if(zuf){const z=f[f.length-1];let H=null,bi=0,bd=9;for(const g of aus)g.forEach((q,i)=>{const d=Math.hypot(q[0]-z[0],q[1]-z[1]);if(d<bd){bd=d;H=g;bi=i}});if(H){const wt=f[Math.max(0,f.length-8)][2];for(let i=bi;i<H.length;i++){H[i][2]=Math.min(3.8,Math.sqrt(H[i][2]**2+wt*wt*Math.min(1,.55+(i-bi)/8)));H[i][2]=eng(H,i)}for(let i=Math.max(0,f.length-14);i<f.length;i++)f[i][2]=Math.min(f[i][2],Math.max(.7,H[Math.min(H.length-1,bi+6)][2]*.92));felder(H)}}
    felder(f);aus.push(f)};
  const seeQ=(q,x0,y0,R0,R1)=>{let x=0,y=0;for(const o of q){x+=o%N;y+=o/N|0}x/=q.length;y/=q.length;const d=Math.hypot(x-x0,y-y0);if(q.length<14||d<R0||d>R1)return null;let b=q[0],bd=99;for(const o of q){const e=Math.hypot(o%N-x,(o/N|0)-y);if(e<bd){bd=e;b=o}}return{a:Math.atan2(y-y0,x-x0),s:b,see:SN[b]+1}};
  const bergQ=(b,x0,y0,R0,R1)=>{const d=Math.hypot(b.x+b.n/2-x0,b.y+b.n/2-y0);if(d<R0||d>R1)return null;const k=[];for(let i=1;i<b.n-1;i++)for(const[x,y,u,v]of[[b.x+i,b.y+b.n,0,-1],[b.x+b.n,b.y+i,-1,0]])if(inM(x,y)){const o=id(x,y);if(!zu(o)&&t[o]!=2&&!SR[o]&&!(quer&&quer[o]))k.push([o,x+.5+u*2.2,y+.5+v*2.2])}if(!k.length)return null;const q=k[r()*k.length|0];return{a:Math.atan2(b.y+b.n/2-y0,b.x+b.n/2-x0),s:q[0],q:[q[1],q[2]],see:0}};
  const ab=(Q,anz,mitte,w0,w1,lang,sp)=>{const W=[];for(const q of Q){if(W.length>=anz)break;if(W.some(v=>Math.abs(((q.a-v+9.42)%6.283)-3.1416)<sp))continue;if(t[q.s]==11)continue;const p=lauf(q.s,mitte,q.see);if(!p||p.length<(mitte?16:7))continue;W.push(q.a);lege(p,q.q,q.see?w0*1.5:w0*.62,w1,lang)}};
  if(alt)for(const p of alt)if(p.length>4)lege(p,null,1,2.4,80);
  const misch=(a,b)=>{const o=[];a=mische(a,r);b=mische(b,r);while(a.length||b.length){if(a.length)o.push(a.pop());if(b.length)o.push(b.pop())}return o},ja=v=>v;
  ab(misch(berge.map(b=>bergQ(b,C,C,22,64)).filter(ja),seen.map(q=>seeQ(q,C,C,19,66)).filter(ja)),Math.max(0,5-(alt?alt.length:0)),1,1.05,2.7,95,.85);
  for(const I of isl)if(I.R>18&&!(alt&&alt.some(p=>Math.hypot(p[0]%N-I.x,(p[0]/N|0)-I.y)<I.R)))ab(mische(berge.map(b=>bergQ(b,I.x,I.y,0,I.R)).filter(ja),r),I.R>60?4:I.R>30?2:1,0,.95,I.R>60?2.5:2,50,1.2);
  // Vorderes Ufer lichten, damit man das Wasser sieht. holz: Umkreis von Holzfällern und Jägern bleibt Wald
  for(let y=1;y<N-2;y++)for(let x=1;x<N-2;x++)if(t[id(x,y)]==11)for(const[a,b]of[[1,0],[0,1],[1,1],[2,1],[1,2],[2,2]]){const o=id(Math.min(N-1,x+a),Math.min(N-1,y+b));if(BAUM(t[o])&&!(holz&&holz[o]))t[o]=r()<.3?6:0}
  return aus.map(f=>f.map(q=>q.map(v=>Math.round(v*100)/100)))}
// Alter Spielstand: Häuser, Straßenkreuzungen und Kurven bleiben, gerade Wege bekommen eine Brücke
function flussAlt(n){const alt=[];if(n.fluss.length){const nutz=n.b.filter(b=>['fischer','lehm','muehle','wasser','flusshafen'].includes(b.k));for(const f of n.fluss){if(!nutz.some(b=>f.some(q=>Math.hypot(q[0]-b.x-1,q[1]-b.y-1)<5.5)))continue;const p=[];for(const q of f){const o=id(q[0]|0,q[1]|0);if(n.T[o]==2){if(p.length)break;continue}if(p[p.length-1]!=o)p.push(o)}if(p.length>4)alt.push(p)}for(let o=0;o<N*N;o++)if(n.T[o]==11)n.T[o]=0}const sperr=new Uint8Array(N*N),quer=new Uint8Array(N*N),W=new Uint8Array(N*N);for(const b of n.b)for(let j=-2;j<B[b.k].n+2;j++)for(let i=-2;i<B[b.k].n+2;i++)if(inM(b.x+i,b.y+j)){const o=id(b.x+i,b.y+j),d=i>=-1&&j>=-1&&i<=B[b.k].n&&j<=B[b.k].n;sperr[o]=Math.max(sperr[o],d?2:1)}for(const o of n.roads)W[o]|=1;for(const l of n.gleis)for(const o of l.p)W[o]|=2;
  for(let o=N;o<N*N-N;o++)if(W[o]){const a=W[o],x=!!(W[o-1]&&W[o+1]),y=!!(W[o-N]&&W[o+N]),nx=W[o-1]||W[o+1],ny=W[o-N]||W[o+N];quer[o]=a==3?3:x&&!ny?1:y&&!nx?2:3}
  // Nur kreuzen, wenn es auch zwei Felder weiter gerade bleibt
  const q2=quer.slice();for(let o=2*N;o<N*N-2*N;o++)if(quer[o]==1&&(quer[o-1]!=1||quer[o+1]!=1)||quer[o]==2&&(quer[o-N]!=2||quer[o+N]!=2))q2[o]=3;const holz=new Uint8Array(N*N);for(const b of n.b)if(['holz','jaeger','sammler'].includes(b.k))for(let j=-6;j<8;j++)for(let i=-6;i<8;i++)if(inM(b.x+i,b.y+j))holz[id(b.x+i,b.y+j)]=1;return fluesse(n.T,n.berge,n.isl,n.seed,sperr,q2,holz,alt)}
// unbewohnte Eilande
function eilande(t,seed){const r=rng(seed+99);for(let k=0,z=0;k<620&&z<44;k++){const x=10+r()*(N-20)|0,y=10+r()*(N-20)|0,R=2.5+r()*3;let frei=1;for(let j=-11;j<=11&&frei;j++)for(let i=-11;i<=11;i++)if(!inM(x+i,y+j)||t[id(x+i,y+j)]!=2){frei=0;break}if(!frei)continue;z++;for(let j=-7;j<8;j++)for(let i=-7;i<8;i++)if(Math.hypot(i,j)+(r()-.5)*1.6<R)t[id(x+i,y+j)]=r()<.35?8:r()<.2?3:0}}
// Alter Spielstand: Heimatinsel wächst, Häfen und Fischer behalten ihre Bucht. O: alte Welt, W: Bauten am Wasser, H: Häfen, fest(o): bleibt wie es war
function wachsen(seed,t,bg,O,fest,W,H,half){const C=N/2,neu=new Uint8Array(N*N).fill(2),nb=[],zu=new Uint8Array(N*N);heimat(seed,neu,nb);
  const kreis=(x,y,R)=>{for(let j=-Math.ceil(R);j<=R;j++)for(let i=-Math.ceil(R);i<=R;i++){const X=Math.round(x+i),Y=Math.round(y+j);if(inM(X,Y)&&Math.hypot(i,j)<=R)zu[id(X,Y)]=1}};
  for(const[x,y]of W)kreis(x,y,6.5);
  for(const h of H){const v=new Int32Array(N*N).fill(-1),q=[];for(const o of h)if(O[o]==2){v[o]=o;q.push(o)}let e=-1;for(let k=0;k<q.length;k++){const p=q[k],x=p%N,y=p/N|0;if(Math.hypot(x-C,y-C)>half+8){e=p;break}for(const[a,b]of D4){const o=id(x+a,y+b);if(inM(x+a,y+b)&&v[o]<0&&O[o]==2){v[o]=p;q.push(o)}}}if(e<0)return false;let X=e%N,Y=e/N|0;const w=Math.hypot(X-C,Y-C),dx=(X-C)/w,dy=(Y-C)/w;for(let d=0;d<M/2+6-w;d+=2)kreis(X+dx*d,Y+dy*d,5.5+d*.13+Math.sin(d*.35)*.9);for(let o=e;;o=v[o]){kreis(o%N,o/N|0,5);if(v[o]==o)break}}
  const frei=o=>!fest(o)&&!zu[o],innen=(b,o,k)=>o%N>=b.x-k&&o%N<b.x+b.n+k&&(o/N|0)>=b.y-k&&(o/N|0)<b.y+b.n+k,gut=nb.filter(b=>{for(let j=-2;j<b.n+2;j++)for(let i=-2;i<b.n+2;i++)if(!frei(id(b.x+i,b.y+j)))return false;return true});
  for(const b of nb)if(!gut.includes(b))for(let j=-3;j<b.n+3;j++)for(let i=-3;i<b.n+3;i++){const o=id(b.x+i,b.y+j);if(FELS(neu[o])&&!gut.some(g=>innen(g,o,0)))neu[o]=0}
  for(let o=0;o<N*N;o++)if(neu[o]!=2&&frei(o))t[o]=neu[o];bg.push(...gut);return true}
// Prüft, ob alle Rohstoffe vom Zentrum aus auf dem Landweg erreichbar sind
function fair(t){const o=S;S={T:t};const f=flood([id(N/2,N/2+1)],p=>!ZU(t[p]))[0],K={erz:0,kohle:0,goldmine:0,stein:0,farm:0,lehm:0,holz:0};let land=0;
  for(let y=OF+1;y<OF+M-4;y+=2)for(let x=OF+1;x<OF+M-4;x+=2){if(f[id(x,y)]>=0)land++;for(const k in K){if(K[k]>4)continue;const n=B[k].n;let ok=1;for(let j=-1;j<=n&&ok;j++)for(let i=0;i<n;i++)if(f[id(x+i,y+j)]<0)ok=0;if(ok&&site(k,x,y)>=.75)K[k]++}}S=o;return land>700&&Object.values(K).every(v=>v>2)}
function newGame(seed){let m;SEA=null;if(seed==null)for(let i=0;i<40;i++){seed=Math.random()*1e9|0;m=genMap(seed);if(fair(m))break}else m=genMap(seed);S={v:9,jfix:null,wfix:0,box:[OF,OF+M],alt:0,ships:[],isl:[...inseln(seed),...m.neu],berge:m.berge,fluss:m.fluss,rel:null,glaube:0,fromm:0,segen:{},seed,era:0,t:0,gold:300,sci:0,cur:'feuer',techs:{},ideas:[],stock:{},b:[],roads:[],T:Array.from(m),goal:0,won:false,nid:1,pop:0,gen:0,use:0,gleis:[],deich:[],gef:1,arm:{},pir:null};
  for(const g in G)S.stock[g]=0;Object.assign(S.stock,{holz:40,nahrung:20,stein:10});const c=N/2-1;addB('zentrum',c-1,c-1);
  for(let i=-6;i<=6;i++)S.roads.push(id(c+i,c+2));piratInit();refresh();return S}
const hausArt=(x,y)=>{let h=Math.imul(x*73856093^y*19349663,1274126177);return((h^h>>>13)>>>0)%5};
function addB(k,x,y){const b={i:S.nid++,k,x,y,prog:0,buf:0,on:0,fire:0};if(k=='haus')Object.assign(b,{lv:1,pop:2,sat:{},up:0,dn:0,miss:[],v:hausArt(x,y)});S.b.push(b);const n=B[k].n;for(let j=0;j<n;j++)for(let i=0;i<n;i++){const q=id(x+i,y+j);if(BAUM(S.T[q]))S.T[q]=0}if(k=='haus')b.vor={};if(k=='posten')b.hold={};if(k=='neben'){b.name=VNAME.find(n=>!S.b.some(q=>q.name==n))||'Stadtteil '+b.i;b.stu=0;b.fok=null}return b}
function radius(k){return(B[k].r||0)+(B[k].r&&idea('kloster')?2:0)}
const dist=(a,b)=>Math.hypot(a.x+B[a.k].n/2-b.x-B[b.k].n/2,a.y+B[a.k].n/2-b.y-B[b.k].n/2);
function site(k,x,y){const s=B[k].site;if(!s)return 1;const n=B[k].n,c=x+n/2-.5,d=y+n/2-.5,R=s[1]+n/2-.5;let z=0;for(let j=Math.floor(d-R);j<=d+R;j++)for(let i=Math.floor(c-R);i<=c+R;i++)if(inM(i,j)&&Math.hypot(i-c,j-d)<=R&&s[0].includes(S.T[id(i,j)]))z++;return Math.min(1,z/s[2])}
function ring(x,y,n){const r=[];for(let i=0;i<n;i++)r.push([x+i,y-1],[x+i,y+n],[x-1,y+i],[x+n,y+i]);return r.filter(p=>inM(...p)).map(p=>id(...p))}
const D4=[[1,0],[-1,0],[0,1],[0,-1]];
function flood(src,ok){const d=new Int16Array(N*N).fill(-1),nx=new Int32Array(N*N).fill(-1),q=[];for(const s of src)if(d[s]<0){d[s]=0;q.push(s)}for(let h=0;h<q.length;h++){const p=q[h],x=p%N,y=p/N|0;for(const[a,b]of D4){const X=x+a,Y=y+b,o=id(X,Y);if(inM(X,Y)&&d[o]<0&&ok(o)){d[o]=d[p]+1;nx[o]=p;q.push(o)}}}return[d,nx]}
// ---- Binnenschifffahrt: Flusshäfen und Seehäfen am selben Wasser. KAEHNE: {i, a, b, p: weiche Linie}
let KAEHNE=[],NAH=null,NAHF=null,NAHK='';
function wasserwege(on){KAEHNE=[];const F=S.b.filter(b=>b.k=='flusshafen'&&b.is<0);for(const b of S.b){b.wasser=false;b.kahn=null}if(!F.length)return[];
  const NK=SEA.length+S.isl.map(i=>i.st).join('');if(NAHF!=SEA||NAHK!=NK){NAHF=SEA;NAHK=NK;NAH=new Uint8Array(N*N);let q=[];for(let o=0;o<N*N;o++)if(!NASS(S.T[o])&&heim(o))q.push(o);for(let k=1;k<7;k++){const z=[];for(const o of q){const x=o%N,y=o/N|0;for(const[a,b]of D4)if(inM(x+a,y+b)){const p=id(x+a,y+b);if(S.T[p]==2&&!NAH[p]){NAH[p]=k;z.push(p)}}}q=z}}
  const w=o=>S.T[o]==11||S.T[o]==2&&(SEA[o]<0||NAH[o]),A=[...F,...S.b.filter(b=>b.k=='hafen'&&b.is<0)],start=b=>{const R=ring(b.x,b.y,B[b.k].n);if(b.k=='hafen')return R.filter(o=>S.T[o]==2&&SEA[o]>=0).slice(0,1);const m=R.filter(o=>S.T[o]==11),s=b.seite??0,n=2,c=[[b.x+1,b.y+n+.5],[b.x-.5,b.y+1],[b.x+1,b.y-.5],[b.x+n+.5,b.y+1]][seite(b.x,b.y,n)<0?0:seite(b.x,b.y,n)];return m.sort((p,q)=>Math.hypot(p%N+.5-c[0],(p/N|0)+.5-c[1])-Math.hypot(q%N+.5-c[0],(q/N|0)+.5-c[1])).slice(0,1)};
  for(const b of A){b.ws=start(b)[0];b.anker=on(b).some(p=>CON[p]>=0)}
  const mehr=[],paar=new Set,E=F.filter(b=>b.ws!=null).map(b=>({b,f:flood([b.ws],w)}));
  for(const{b,f}of E){const z=A.filter(q=>q!=b&&q.ws!=null&&f[0][q.ws]>5).sort((p,q)=>f[0][p.ws]-f[0][q.ws]),t=z.find(q=>q.anker)||null;if(!b.anker&&t){b.wasser=true;mehr.push(b)}
    const zu=t||(z.find(q=>q.k=='flusshafen')&&null);if(!zu)continue;b.kahn=zu.i;if(!zu.kahn&&zu.k=='flusshafen')zu.kahn=b.i;const k=Math.min(b.i,zu.i)+'-'+Math.max(b.i,zu.i);if(paar.has(k))continue;paar.add(k);const p=[];for(let o=zu.ws;o>=0;o=f[1][o])p.push(o);p.reverse();KAEHNE.push({i:b.i,a:b.i,b:zu.i,p:wasserlinie(p)})}
  return mehr}
function wasserlinie(p){let c=p.map((o,i)=>{if(i>1&&i<p.length-2&&S.T[o]==2&&NAH[o]==1){let b=o,bd=9;for(let j=-2;j<3;j++)for(let k=-2;k<3;k++){const q=o+k+j*N;if(NAH[q]>=2&&S.T[q]==2&&Math.hypot(k,j)<bd){bd=Math.hypot(k,j);b=q}}o=b}const x=o%N+.5,y=(o/N|0)+.5;let b=null,bd=1.7;if(S.T[o]==11)for(const f of S.fluss){if(Math.abs(f[0][0]-x)>f.length&&Math.abs(f[f.length-1][0]-x)>f.length)continue;for(const q of f){const d=Math.hypot(q[0]-x,q[1]-y);if(d<bd){bd=d;b=q}}}return b?[b[0],b[1]]:[x,y]});for(let k=0;k<5;k++)c=c.map((q,i)=>i&&i<c.length-1?[(c[i-1][0]+2*q[0]+c[i+1][0])/4,(c[i-1][1]+2*q[1]+c[i+1][1])/4]:q);return c}
// ---- Hochwasser: Im Frühling tritt der Fluss bis zu drei Felder über die Ufer, Deiche halten ihn auf
let DM=new Uint8Array(N*N),FLT=null;const FLD=80,STD=45,WEITE=3;
function flutfeld(deich=1){const f=new Uint8Array(N*N),q=[];for(let o=0;o<N*N;o++)if(S.T[o]==11){f[o]=255;q.push(o)}const n=new Uint8Array(N*N);for(let h=0;h<q.length;h++){const o=q[h];if(n[o]>=WEITE)continue;const x=o%N,y=o/N|0;for(const[a,b]of D4){const X=x+a,Y=y+b;if(!inM(X,Y))continue;const p=id(X,Y);if(f[p]||ZU(S.T[p])||deich&&DM[p])continue;n[p]=n[o]+1;f[p]=235-50*n[p];q.push(p)}}return f}
const pegel=()=>{if(!S.flut)return 0;const t=S.t-S.flut,a=Math.min(1,t/14),b=Math.min(1,(FLD-t)/18);return Math.max(0,Math.min(a,b))};
const fest4=b=>B[b.k].fluss||B[b.k].kuest||['fischer','lehm','hafen','posten'].includes(b.k);
const imWasser=(b,f)=>{if(fest4(b))return false;const n=B[b.k].n;for(let j=0;j<n;j++)for(let i=0;i<n;i++)if(f[id(b.x+i,b.y+j)])return true;return false};
function flutStart(){S.flut=S.t;FLT=flutfeld();const a=S.b.filter(b=>imWasser(b,FLT)).length;say(a?'Hochwasser! Der Fluss tritt über die Ufer. '+a+(a==1?' Gebäude steht':' Gebäude stehen')+' bald unter Wasser.':'Hochwasser! Der Fluss tritt über die Ufer, deine Gebäude liegen sicher.',a?'bad':'')}
function sturmStart(){S.sturm=S.t+STD;const n=S.ships.filter(s=>s.p&&s.d>1).length;for(const s of S.ships)s.pr=0;say('Sturm auf See! '+(n?n+(n==1?' Schiff ist':' Schiffe sind')+' draußen. ':'')+'Wer im Hafen liegt, wartet ab.','bad')}
const stuermt=()=>S.sturm>S.t;
const wuerfel=(a,b)=>{let h=Math.imul(a*7919+b*104729^S.seed,2654435761);h=Math.imul(h^h>>>15,2246822519);return((h^h>>>13)>>>0)/4294967296};
function gefahr(){const j=jahr(),y=Math.floor(S.t/JL/4);
  if(S.gef&&S.jfix==null&&S.era){
    if(S.fluss.length&&wuerfel(y,1)<.62){if(j.i==3&&j.p>.55&&S.fw!=y){S.fw=y;const f=flutfeld(),a=S.b.filter(b=>imWasser(b,f)).length;if(a)say('In den Bergen liegt viel Schnee. Im Frühling droht Hochwasser: '+a+(a==1?' Gebäude ist':' Gebäude sind')+' gefährdet. Baue Deiche am Fluss.','bad')}}
    if(j.i==0&&y>0&&S.fluss.length&&wuerfel(y-1,1)<.62&&j.p>.17&&j.p<.4&&S.fj!=y){S.fj=y;flutStart()}
    if((j.i==2&&wuerfel(y,6)<.75||j.i==1&&wuerfel(y,5)<.2)&&harbour()&&j.p>.3+.35*wuerfel(y*4+j.i,3)&&j.p<.9&&S.sj!=y*4+j.i){S.sj=y*4+j.i;sturmStart()}}
  if(S.flut){const p=pegel(),t=S.t-S.flut;if(!FLT)FLT=flutfeld();for(const b of S.b){b.nass=p>.45&&imWasser(b,FLT)?1:0;if(b.nass)b.war=1}
    if(t>=FLD||t<0){const w=S.b.filter(b=>b.war),o=flutfeld(0),g=S.b.filter(b=>!b.war&&imWasser(b,o)).length,k=Math.min(Math.max(0,Math.floor(S.gold)),w.length*(4+4*S.era));S.gold-=k;let m=0;for(const b of S.b){if(b.war&&(b.k=='farm'||b.k=='schaf')){b.schlick=S.t+JL*3;m++}b.war=b.nass=0}S.flut=null;FLT=null;
      say('Das Hochwasser ist vorbei. '+(w.length?w.length+(w.length==1?' Gebäude stand':' Gebäude standen')+' unter Wasser, das Aufräumen kostet '+k+' Gold.':'Kein Gebäude kam zu Schaden.')+(g?' Deine Deiche haben '+g+(g==1?' Gebäude':' Gebäude')+' geschützt.':'')+(m?' Der Flussschlamm düngt die Felder: +25 % Ertrag bis zum Winter.':''),w.length?'':'goal')}}
  if(S.sturm&&!stuermt()){S.sturm=0;say('Der Sturm hat sich gelegt.','goal')}}
const sicher=s=>{const m=s.p.length-1,q=s.p[Math.max(0,Math.min(m,Math.round(s.d)))];return S.b.some(b=>b.k=='turm'&&b.con&&Math.hypot(b.x+1-q[0],b.y+1-q[1])<=B.turm.r)};
// Deich: ein Feld Stein, liegt auch über Wegen
const deichGeht=o=>!DM[o]&&!BM[o]&&!RL[o]&&!ZU(S.T[o])&&colony(o)>0;
function deich(l){const out=[];for(const o of l){if(!deichGeht(o)||lack(B.deich.k).length)continue;pay(B.deich.k);if(BAUM(S.T[o]))S.T[o]=0;S.deich.push(o);DM[o]=1;out.push(o)}if(out.length)refresh();return out}
function refresh(){DM=new Uint8Array(N*N);S.deich=S.deich||[];for(const o of S.deich)DM[o]=1;if(S.flut)FLT=flutfeld();BM=new Int32Array(N*N);RD=new Uint8Array(N*N);RL=new Uint8Array(N*N);S.gleis=(S.gleis||[]).filter(l=>S.b.some(b=>b.i==l.a)&&S.b.some(b=>b.i==l.b));for(const l of S.gleis)for(const o of l.p)RL[o]=1;for(const r of S.roads)RD[r]=1;for(const b of S.b){const n=B[b.k].n;for(let j=0;j<n;j++)for(let i=0;i<n;i++)BM[id(b.x+i,b.y+j)]=b.i}
  const z=S.b.find(b=>b.k=='zentrum'),on=b=>ring(b.x,b.y,B[b.k].n).filter(p=>RD[p]),quellen=S.b.filter(b=>b.k=='zentrum'||b.k=='neben'||b.k=='posten');CON=flood(quellen.flatMap(on),o=>RD[o])[0];if(!SEA){BT=new Uint8Array(N*N);for(const g of S.berge)for(let j=0;j<g.n;j++)for(let i=0;i<g.n;i++)BT[id(g.x+i,g.y+j)]=1;SEA=flood([0],o=>S.T[o]==2)[0];ISL=new Int8Array(N*N);for(let y=0;y<N;y++)for(let x=0;x<N;x++)ISL[id(x,y)]=islCalc(x,y)}for(const b of S.b){b.is=islOf(b.x,b.y);b.gi=null;if(b.is>=0&&S.isl[b.is].gr){b.gi=b.is;b.is=-1}}
  const mehr=wasserwege(on);if(mehr.length)CON=flood([...quellen,...mehr].flatMap(on),o=>RD[o])[0];
  for(const b of S.b){b.rd=on(b).filter(p=>CON[p]>=0);b.con=b==z||b.k=='posten'||b.k=='neben'||b.wasser||b.rd.length>0;if(B[b.k].sea||b.k=='posten'||b.k=='neben'&&b.gi!=null)b.quay=quay(b.x,b.y,B[b.k].n);b.eff=site(b.k,b.x,b.y);if(B[b.k].fluss)b.seite=Math.max(0,seite(b.x,b.y,B[b.k].n))}
  {const mu=S.b.filter(b=>b.k=='muehle'&&b.con);for(const b of S.b)if(b.k=='baecker'||b.k=='brauer'||b.k=='farm')b.mu=mu.some(m=>dist(m,b)<=radius('muehle')+.01)}
  {const fh=S.b.filter(b=>b.k=='flusshafen'&&b.con&&b.kahn);for(const b of S.b)b.fh=!!B[b.k].out&&fh.some(m=>dist(m,b)<=radius('flusshafen')+.01)}
  const st=S.b.filter(b=>(b==z||b.k=='posten'||B[b.k].cap)&&b.con);[DF,NX]=flood(st.flatMap(b=>b.rd),o=>RD[o]);[MF,MX]=flood(S.b.filter(b=>(b.k=='markt'||b.k=='neben')&&b.con).flatMap(b=>b.rd),o=>RD[o]);
  for(const b of S.b){b.gate=b.rd.slice().sort((p,q)=>DF[p]-DF[q])[0];if(b.k=='haus'){b.sv={};for(const s of S.b)if(B[s.k].r&&s.con&&dist(s,b)<=radius(s.k)+.01)b.sv[s.k]=1;if(b.sv.neben)b.sv.brunnen=1;if(b.sv.brunnen)b.sv.feuer=1;if(b.sv.kloster)b.sv.tempel=1;b.heilig=!!(b.sv.schrein||b.sv.tempel);b.mg=b.rd.filter(p=>MF[p]>=0).sort((p,q)=>MF[p]-MF[q])[0];if(b.mg!=null&&MF[b.mg]<=26||S.alt)b.sv.markt=1}}
  viertel();bahnnetz();dirty=true}
// ---- Stadtteile: jedes Gebäude der Heimatinsel gehört zum nächsten Zentrum, höchstens 34 Felder weit zu einem Nebenzentrum
const VREICH=34,VABST=24,VMAX=24,STUFE=[['Siedlung',0],['Dorf',60],['Viertel',150],['Bezirk',300]];
const FOK={wohnen:['Wohnviertel','Steuern +15 %'],handwerk:['Handwerksviertel','Handwerk und Fabriken +20 %'],bauern:['Bauernviertel','Nahrung und Korn +20 %'],bergbau:['Bergbauviertel','Rohstoffe +20 %'],wissen:['Gelehrtenviertel','Wissen +20 %']};
const VNAME=['Neustadt','Oberdorf','Seefeld','Lindenau','Bergheim','Rosenthal','Mühlbach','Sonnenhang','Eichwald','Weststadt','Birkenau','Steinbruck','Wiesengrund','Hafenfeld','Königstal','Ulmenhof','Sandhafen','Fernau','Neuwerder','Morgental','Palmstadt','Klippenau','Goldbach','Nordhafen'];
const VT=new Map,teile=()=>S.b.filter(b=>b.k=='neben');
function viertel(){VT.clear();const n=teile(),z=S.b.find(b=>b.k=='zentrum');for(const c of n)VT.set(c.i,c);for(const b of S.b){b.vt=0;if(b.is>=0||b==z)continue;if(b.k=='neben'){b.vt=b.i;continue}let d=dist(b,z);for(const c of n){const e=dist(b,c);if(e<d&&e<=VREICH){d=e;b.vt=c.i}}}
  if(n.length){const f=flood(ring(z.x,z.y,3).filter(o=>RD[o]),o=>RD[o]);for(const c of n){const p=ring(c.x,c.y,3).filter(o=>RD[o]&&f[0][o]>=0).sort((a,b)=>f[0][a]-f[0][b])[0];c.netz=p!=null||c.gi!=null&&S.ships.some(s=>s.m=='route'&&s.is==c.gi);if(p==null)c.post=null;else{const w=[p];let q=p;while(f[1][q]>=0){q=f[1][q];w.push(q)}c.post=w}}}}
// ---- Bahn: Strecken zwischen Haltestellen. S.gleis: {a,b: Haltestellen, p: Felder}
const STN=b=>b.k=='halt'||b.k=='bahnhof',GPREIS={gold:12,stahl:.4,holz:.4};
// Günstigster Weg von einer Haltestelle zu allen anderen: über Land, notfalls als Tram durch Straßen, möglichst gerade
function strecken(a,ohneMeer){const D=new Float64Array(N*N*4).fill(1e9),V=new Int32Array(N*N*4).fill(-1),H=[],put=(k,d)=>{let i=H.push([d,k])-1;while(i){const p=i-1>>1;if(H[p][0]<=d)break;H[i]=H[p];i=p}H[i]=[d,k]},pop=()=>{const t=H[0],e=H.pop();if(H.length){let i=0;for(;;){let c=2*i+1;if(c>=H.length)break;if(c+1<H.length&&H[c+1][0]<H[c][0])c++;if(H[c][0]>=e[0])break;H[i]=H[c];i=c}H[i]=e}return t};
  const nah=new Uint8Array(N*N);{let q=[];for(let o=0;o<N*N;o++)if(!NASS(S.T[o])&&heim(o)){nah[o]=9;q.push(o)}for(let k=1;k<5;k++){const z=[];for(const o of q){const x=o%N,y=o/N|0;for(const[a,b]of D4)if(inM(x+a,y+b)){const p=id(x+a,y+b);if(!nah[p]){nah[p]=k;z.push(p)}}}q=z}}
  const frei=o=>!BM[o]&&!ZU(S.T[o])&&heim(o),nass=o=>NASS(S.T[o])&&!(ohneMeer&&SEA[o]>=0&&S.T[o]==2&&!RL[o])&&nah[o]&&!RD[o]&&heim(o),w=o=>NASS(S.T[o])?(RL[o]?1.5:4):RL[o]?1.5:RD[o]?2.1:BAUM(S.T[o])?1.25:1,ziel=new Map,off=new Set;for(const b of S.b)if(STN(b)&&b!=a&&b.con&&b.is<0&&!S.gleis.some(l=>l.a==a.i&&l.b==b.i||l.a==b.i&&l.b==a.i)){off.add(b.i);for(const o of ring(b.x,b.y,B[b.k].n))if(frei(o))(ziel.get(o)||ziel.set(o,[]).get(o)).push(b)}
  for(const o of ring(a.x,a.y,B[a.k].n))if(frei(o))for(let d=0;d<4;d++){D[o*4+d]=0;put(o*4+d,0)}const E=[];
  while(H.length&&off.size){const[d,k]=pop();if(d>D[k])continue;const o=k>>2,r=k&3;if(d&&ziel.has(o))for(const b of ziel.get(o))if(off.delete(b.i)){const p=[];for(let q=k;q>=0;q=V[q])p.push(q>>2);p.reverse();const p2=p.filter((v,i)=>v!=p[i-1]);if(p2.length>4){const nb=p2.filter(v=>!RL[v]&&NASS(S.T[v])).length,n=p2.filter(v=>!RL[v]).length+nb*2;E.push({b,p:p2,br:nb,k:{gold:Math.max(60,n*GPREIS.gold),stahl:Math.ceil(n*GPREIS.stahl),holz:Math.ceil(n*GPREIS.holz)}})}}
    const x=o%N,y=o/N|0;for(let q=0;q<4;q++){if(d&&(q^r)==1)continue;const X=x+D4[q][0],Y=y+D4[q][1],z=id(X,Y);if(!inM(X,Y)||!frei(z)&&!nass(z))continue;if(q!=r&&d&&(NASS(S.T[o])||NASS(S.T[z])))continue;if(!d&&NASS(S.T[z]))continue;const e=d+w(z)+(d&&q!=r?1.6:0)+(q!=r&&RD[o]&&!RL[o]?.8:0),kk=z*4+q;if(e<D[kk]){D[kk]=e;V[kk]=k;put(kk,e)}}}
  if(!ohneMeer&&E.some(e=>e.zu=sperrt(e.p.filter(o=>!RL[o])))){const F=strecken(a,true);return E.map(e=>sperrt(e.p.filter(o=>!RL[o]))?F.find(f=>f.b==e.b):e).filter(Boolean).sort((u,v)=>u.p.length-v.p.length)}
  return E.sort((u,v)=>u.p.length-v.p.length)}
function gleisBau(a,e){const f=lack(e.k);if(f.length)return'Es fehlt: '+f.map(g=>g=='gold'?'Gold':G[g]).join(', ');if(e.p.some(o=>BM[o]||FELS(S.T[o])||NASS(S.T[o])&&RD[o]))return'Der Weg ist inzwischen verbaut';if(sperrt(e.p.filter(o=>!RL[o])))return'Diese Bahnbrücke würde deinem Hafen den Weg versperren';pay(e.k);for(const o of e.p)if(BAUM(S.T[o]))S.T[o]=0;S.gleis.push({i:S.nid++,a:a.i,b:e.b.i,p:e.p});refresh();return''}
const LPREIS=l=>({gold:Math.floor(l.p.length*GPREIS.gold*.5),stahl:Math.floor(l.p.length*GPREIS.stahl*.5)});
function gleisWeg(l){S.gleis=S.gleis.filter(q=>q!=l);const k=LPREIS(l);S.gold+=k.gold;S.stock.stahl=Math.max(S.stock.stahl,Math.min(cap(),S.stock.stahl+k.stahl));refresh()}
// Welche Stadtteile hängen per Bahn an der Hauptstadt? Und was bringt jede Strecke ein?
function bahnnetz(){const at=i=>S.b.find(b=>b.i==i),g=new Map;const fin=i=>{while(g.has(i)&&g.get(i)!=i)i=g.get(i);return i};for(const l of S.gleis){for(const i of[l.a,l.b])if(!g.has(i))g.set(i,i);l.ok=at(l.a).con&&at(l.b).con;if(l.ok)g.set(fin(l.a),fin(l.b))}const h=new Set;for(const i of g.keys())if(!at(i).vt&&at(i).con)h.add(fin(i));for(const c of VT.values())c.bahn=[...g.keys()].some(i=>at(i).vt==c.i&&at(i).con&&h.has(fin(i)))}
function fahrgeld(){let s=0,m=S.pop;for(const c of VT.values())m-=c.ew||0;for(const l of S.gleis){const e=i=>{const b=S.b.find(b=>b.i==i);return b.vt?VT.get(b.vt)?.ew||0:m},va=S.b.find(b=>b.i==l.a).vt,vb=S.b.find(b=>b.i==l.b).vt;l.u=4+l.p.length*.08;l.geld=!l.ok?0:va==vb?6:Math.min(90,Math.min(e(l.a),e(l.b))*.22);s+=l.geld-l.u}return s}
const teil=b=>b.vt?VT.get(b.vt):null,schwer=(b,f)=>{const c=teil(b);return c&&c.fok==f};
function fokus(b,f){if(!FOK[f]||b.fok==f)return false;if(b.fok){if(S.gold<200)return false;S.gold-=200}b.fok=f;return true}
function islCalc(x,y){return S.isl.findIndex(i=>Math.hypot(x-i.x,y-i.y)<i.R+6)}
const islOf=(x,y)=>ISL[id(x,y)],heim=o=>ISL[o]<0||S.isl[ISL[o]].gr&&S.isl[ISL[o]].st>1;
// Flussseite eines Gebäudes: 0 vorn links, 1 hinten links, 2 hinten rechts, 3 vorn rechts
function seite(x,y,n){const z=[0,0,0,0];for(let i=0;i<n;i++)[[x+i,y+n],[x-1,y+i],[x+i,y-1],[x+n,y+i]].forEach(([a,b],k)=>{if(inM(a,b)&&S.T[id(a,b)]==11)z[k]+=k==0||k==3?1.01:1});const m=Math.max(...z);return m<1?-1:z.indexOf(m)}
const FLK=[1.25,.9,1,.55];
// ---- Feste: einmal je Jahreszeit, drei Spielminuten lang
const FEST={ernte:{j:2,name:'Erntefest',k:{brot:30,nahrung:30,gold:150},t:'Kränze, Kürbisse und Tanz auf dem Marktplatz.'},winter:{j:3,name:'Wintermarkt',k:{holz:30,nahrung:30,gold:300},t:'Tanne, Lichterketten und warme Stände auf dem Marktplatz.'}},FDAUER=180;
const festAn=()=>S.fest&&S.fest.bis>S.t?S.fest.k:null,festNr=()=>Math.floor(S.t/JL),festJetzt=()=>Object.keys(FEST).find(k=>FEST[k].j==jahr().i);
function festWarum(k){if(!k)return'Im Moment ist keine Festzeit';if(festAn())return'Es wird schon gefeiert';if(!S.b.some(b=>b.k=='markt'&&b.con))return'Dafür brauchst du einen Marktplatz';if(S.fnr===festNr())return'In dieser Jahreszeit wurde schon gefeiert';const l=lack(FEST[k].k);return l.length?'Es fehlt: '+l.map(g=>g=='gold'?'Gold':G[g]).join(', '):''}
function feiern(k){if(festWarum(k))return false;pay(FEST[k].k);S.fest={k,bis:S.t+FDAUER};S.fnr=festNr();dirty=true;say('Das Fest beginnt: '+FEST[k].name+'! Drei Minuten lang sind alle zufrieden und zahlen 25 % mehr Steuern.','goal');return true}
function quay(x,y,n){return ring(x,y,n).find(o=>S.T[o]==2&&SEA[o]>=0)??-1}
const post=i=>S.isl[i].gr?S.b.find(b=>b.k=='neben'&&b.gi==i&&b.quay>=0):S.b.find(b=>b.k=='posten'&&b.is==i),HCAP=60;
const store=b=>b.is>=0?(post(b.is)||{hold:{}}).hold:S.stock,room=(b,g)=>(b.is>=0?HCAP:cap())-(store(b)[g]||0);
function path(p){const r=[p];while(NX[p]>=0){p=NX[p];r.push(p)}return r}
function cap(){return 50+S.b.reduce((s,b)=>s+(b.con&&B[b.k].cap||0)+(b.k=='neben'?20*(b.stu||0):0),0)}
function cost(k){const o={},f=k=='neben'?1+.5*cnt(k):1;for(const g in B[k].k)o[g]=Math.ceil(B[k].k[g]*f*(g!='gold'&&idea('bau')?.8:1));return o}
const have=g=>g=='gold'?S.gold:S.stock[g];
const lack=k=>Object.entries(k).filter(([g,n])=>have(g)<n).map(([g])=>g);
function pay(k,f=1){for(const g in k)if(g=='gold')S.gold-=k[g]*f;else S.stock[g]=Math.max(0,S.stock[g]-k[g]*f)}
const open=k=>k!='zentrum'&&k!='posten'&&B[k].e<=S.era&&(!B[k].tech||has(B[k].tech));
function why(k,x,y){const n=B[k].n;for(let j=0;j<n;j++)for(let i=0;i<n;i++){const X=x+i,Y=y+j;if(!inM(X,Y))return'Außerhalb der Insel';const o=id(X,Y);if(BM[o]||RD[o])return'Hier ist schon gebaut';if(DM[o])return'Hier steht ein Deich';if(RL[o])return'Hier liegen Gleise';if(ZU(S.T[o]))return NASS(S.T[o])?'Nicht auf Wasser':BT[o]?'Der Berg ist zu steil. Baue an seinen Fuß':'Nicht auf Felsen'}
  const I=islOf(x,y),d=B[k];if(PM&&!S.pir?.aus&&I>=0&&S.isl[I].pi)return'Hier herrschen die Piraten';if(k=='neben'){if(I>=0&&!S.isl[I].gr)return'Nebenzentren gehen nur auf der Heimatinsel und den großen Inseln';if(I>=0&&S.isl[I].st<2)return'Gründe hier zuerst eine Siedlung (Seekarte)';if(cnt(k)>=VMAX)return'Mehr als '+VMAX+' Stadtteile verwaltet dein Rathaus nicht';const c=S.b.find(b=>(b.k=='zentrum'||b.k=='neben')&&dist({k,x,y},b)<VABST);if(c)return'Zu nah am '+(c.k=='neben'?'Stadtteil '+c.name:'Hauptzentrum')+': mindestens '+VABST+' Felder Abstand'}if(I>=0){if(S.isl[I].st<1)return'Diese Insel ist noch unerforscht';if(S.isl[I].st<2)return S.isl[I].gr?'Gründe hier zuerst eine Siedlung (Seekarte)':'Gründe hier zuerst eine Kolonie (Seekarte)';if(!S.isl[I].gr&&k!='turm'&&(!d.out||d.in||d.watt))return'In Kolonien gehen nur Betriebe, die Rohstoffe oder Pflanzen liefern'}
  if(d.isl&&(I<0||S.isl[I].g!=d.isl&&!INSEL[S.isl[I].g][3]?.includes(d.isl)))return d.d;if(d.sea&&quay(x,y,n)<0)return'Muss direkt am offenen Meer stehen';if(d.kuest&&quay(x,y,n)<0)return'Muss am offenen Meer stehen';if(d.fluss&&seite(x,y,n)<0)return'Muss direkt am Fluss stehen';if(k=='wasser'&&S.b.some(b=>b.k=='wasser'&&dist({k,x,y},b)<12))return'Zu nah am nächsten Wasserkraftwerk: mindestens 12 Felder Abstand';
  if(B[k].site&&!site(k,x,y))return B[k].d;if(B[k].max&&cnt(k)>=B[k].max)return'Nur einmal möglich';const l=lack(cost(k));if(l.length)return'Es fehlt: '+l.map(g=>g=='gold'?'Gold':G[g]).join(', ');return''}
function build(k,x,y){if(!open(k)||why(k,x,y))return null;const k2=cost(k);pay(k2);const b=addB(k,x,y);if(k=='neben'){for(const o of ring(x,y,3))if(WIESE(S.T[o])&&!BM[o]&&!RD[o]){S.roads.push(o);S.T[o]=0}}refresh();if(k=='fusion')S.fus=b.i;return b}
// Brücken: gerades Stück Weg übers Wasser, Land an beiden Enden, höchstens zehn Felder
const BMAX=10,BPREIS=()=>S.era<2?{gold:12,holz:2}:{gold:18,stein:2};
function sperrt(neu){const w=[...neu].filter(o=>S.T[o]==2&&SEA[o]>=0);if(!w.length)return false;const z=new Set(w),f=flood([0],o=>S.T[o]==2&&!z.has(o)&&!RD[o]&&!RL[o])[0];return S.b.some(b=>b.quay>=0&&f[b.quay]<0)}
function bruecken(l){const ok=new Set;let grund='';for(let i=0;i<l.length;i++){if(!NASS(S.T[l[i]]))continue;let j=i;while(j<l.length&&NASS(S.T[l[j]]))j++;const a=l[i-1],z=l[j],land=o=>o!=null&&!ZU(S.T[o])&&!BM[o]&&colony(o)>0;let g='';const s=l[i]-(a??0);if(!land(a)||!land(z))g='Eine Brücke braucht Land an beiden Enden';else if(j-i>BMAX)g='Zu weit: Eine Brücke reicht höchstens '+BMAX+' Felder';else for(let k=i;k<=j;k++)if(l[k]-l[k-1]!=s)g='Brücken gehen nur geradeaus';const t=l.slice(i,j);if(!g&&t.some(o=>RL[o]))g='Hier liegt schon eine Bahnbrücke';if(!g&&t.some(o=>!RD[o])&&sperrt(t))g='Diese Brücke würde deinem Hafen den Weg versperren';if(g)grund=g;else for(const o of t)ok.add(o);i=j}return{ok,grund}}
const colony=o=>{const i=islOf(o%N,o/N|0);return i<0?1:S.isl[i].st>1?2:0};
function road(list){let n=0,out=[];const br=bruecken(list).ok,neu=[...br].filter(o=>!RD[o]).length,bp=BPREIS(),bk={};for(const g in bp)bk[g]=bp[g]*neu;const geht=neu&&!lack(bk).length;if(geht)pay(bk);for(const o of list){if(NASS(S.T[o])&&br.has(o)&&geht&&!RD[o]){S.roads.push(o);out.push(o);n++;continue}if(RD[o]||BM[o]||S.gold<1||ZU(S.T[o])||colony(o)==0)continue;S.gold--;if(BAUM(S.T[o]))S.T[o]=0;S.roads.push(o);out.push(o);n++}if(n)refresh();return out}
function raze(o){if(DM[o]){S.deich=S.deich.filter(q=>q!=o);refresh();return true}if(!RD[o]&&!BM[o]&&RL[o]){const l=S.gleis.filter(l=>l.p.includes(o)).pop();if(!l)return false;gleisWeg(l);return true}if(RD[o]){const w=new Set([o]);if(NASS(S.T[o]))for(const p of w)for(const[a,b]of D4){const q=p+a+b*N;if(RD[q]&&NASS(S.T[q]))w.add(q)}S.roads=S.roads.filter(r=>!w.has(r));refresh();return true}const b=S.b.find(b=>b.i==BM[o]);if(!b||b.k=='zentrum'||b.k=='posten')return false;S.b=S.b.filter(q=>q!=b);const k=cost(b.k),C=cap();for(const g in k)if(g=='gold')S.gold+=k[g]*.5;else S.stock[g]=Math.min(Math.max(C,S.stock[g]),S.stock[g]+Math.floor(k[g]*.5));refresh();return true}
function advInfo(){const a=ADV[S.era+1];if(!a)return null;const t=Object.keys(S.techs).filter(k=>T[k][0]==S.era).length;return{a,t,ok:S.pop>=a.pop&&t>=a.tech&&!lack(a.k).length}}
function advance(i){const n=advInfo();if(!n||!n.ok||!IDEA[S.era+1][i])return false;pay(n.a.k);S.era++;S.ideas.push(i);S.cur=null;refresh();return true}
// ---- Jahreszeiten (je 8 Spielminuten) und Wetter. Beides hängt nur an der Spielzeit
const JZ=['Frühling','Sommer','Herbst','Winter'],JL=480,WL=80;
const JERNTE=[1.1,1.2,1.4,.45],JSAMMEL=[1.05,1.15,1.25,.7],JSONNE=[1,1.25,.8,.5],JWIND=[1.1,.85,1.2,1.3];
function jahr(){return S.jfix!=null?{i:S.jfix,p:.5}:{i:Math.floor(S.t/JL)%4,p:S.t%JL/JL}}
const weich01=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
function wetter(){const o={regen:0,schnee:0,nebel:0,gewitter:0};if(stuermt())return{regen:.85,schnee:0,nebel:0,gewitter:1};if(S.flut&&pegel()>.2)return{regen:.55,schnee:0,nebel:0,gewitter:0};if(S.wfix)return o;const k=Math.floor(S.t/WL),p=S.t%WL/WL,e=weich01(0,.14,p)*(1-weich01(.86,1,p));if(k<3&&S.jfix==null)return o;let h=Math.imul(k+7^S.seed,2654435761);h=Math.imul(h^h>>>15,2246822519);const w=((h^h>>>13)>>>0)/4294967296,i=S.jfix??Math.floor(k*WL/JL)%4;
  if(i==0){if(w<.30)o.regen=.6*e;else if(w<.36)o.nebel=.7*e}if(i==1){if(w<.10)o.regen=.7*e;else if(w<.20)o.regen=o.gewitter=e}if(i==2){if(w<.32)o.regen=.8*e;else if(w<.38)o.regen=o.gewitter=e;else if(w<.56)o.nebel=e}if(i==3){if(w<.5)o.schnee=(.5+w)*e;else if(w<.6)o.nebel=.6*e}return o}
let WET={regen:0,schnee:0,nebel:0,gewitter:0};
function bonus(b){const d=B[b.k];let m=1;if(d.cat=='handwerk'||b.k=='konserve'){if(has('band'))m+=.3;if(idea('zunft'))m+=.2;if(idea('fabrik'))m+=.2}if(d.cat=='rohstoff'&&idea('fabrik'))m+=.2;if(b.k=='farm'&&has('felder'))m+=.3;const f=S.fromm;if(S.rel=='sonne'&&(b.k=='sammler'||b.k=='farm'))m+=.25*f;if(S.rel=='berg'&&(d.site&&d.site[0].includes&&typeof d.site[0]!='string'&&!d.site[0].includes(2)||'erz kohle kupfer'.includes(b.k)))m+=.3*f;if(S.rel=='flut'&&b.k=='fischer')m+=.4*f;if(segen('fleiss'))m+=.3;if(segen('ernte')&&(d.out=='nahrung'||d.out=='korn'))m*=2;const j=jahr().i;if(b.schlick>S.t)m*=1.25;if(b.k=='fischer'&&stuermt())m*=.4;if(b.k=='farm')m*=JERNTE[j]*(WET.regen>.3?1.15:1);if(b.k=='sammler')m*=JSAMMEL[j];const c=teil(b);if(c&&c.fok){if(c.fok=='handwerk'&&(d.cat=='handwerk'&&b.k!='schaf'&&b.k!='jaeger'||b.k=='konserve')||c.fok=='bauern'&&(d.cat=='nahrung'&&b.k!='konserve'||b.k=='schaf'||b.k=='jaeger')||c.fok=='bergbau'&&d.cat=='rohstoff')m*=1.2}if(c&&c.bahn)m*=1.1;if(b.mu)m*=j==3?1.15:1.35;if(b.fh&&j!=3)m*=1.15;return m}
let RATE={},acc=0;
function tick(dt){S.t+=dt;acc+=dt;const C=cap(),sp=1.6*(has('rad')?1.4:1)*(has('pferd')?1.25:1)*(has('bahn')?1.3:1),voll=has('pferd')?8:4;for(const b of S.b)if(b.shop)einkauf(b,dt);
  for(const b of S.b){const d=B[b.k];if(b.car){const c=b.car;c.d+=dt*sp;const L=c.p.length;if(!c.back&&c.d>=L-1){c.back=1;const n=Math.min(c.n,Math.max(0,room(b,d.out))),h=store(b);h[d.out]=(h[d.out]||0)+n;if(b.is<0)note(d.out,n,0)}if(c.d>=2*(L-1))b.car=null}
    if(b.fire){b.fire+=dt;if(b.fire>45){S.b=S.b.filter(q=>q!=b);refresh();say(d.name+' ist abgebrannt. Brunnen und Wachtürme schützen vor Feuer.','bad')}continue}
    if(b.nass&&d.t){b.st='Überflutet';continue}if(!d.t||!b.con)continue;let e=b.eff*S.lab*bonus(b)*(d.watt?S.pw:1);if(S.gold<-50)e*=.5;b.st='';
    if(d.out&&b.buf>=voll){b.st=room(b,d.out)<=0?(b.is<0?'Lager voll':'Außenposten voll, Schiff nötig'):'Wartet auf Träger'}
    else{if(d.in&&!b.on){const f=Object.keys(d.in).filter(g=>S.stock[g]<d.in[g]);if(f.length){b.st='Es fehlt '+f.map(g=>G[g]).join(', ')}else{for(const g in d.in){S.stock[g]-=d.in[g];note(g,0,d.in[g])}b.on=1}}
      if(!d.in||b.on){b.prog+=dt*(d.power?S.load||.1:e)/d.t;if(b.prog>=1){b.prog=0;b.on=0;if(d.out)b.buf++;if(d.coin)S.gold+=d.coin}}}
    if(d.out&&b.buf>=1&&!b.car&&b.gate!=null&&DF[b.gate]>=0&&room(b,d.out)>0){b.car={p:path(b.gate),d:0,n:b.buf,g:d.out};b.buf=0}}
  sail(dt);militaer(dt);while(acc>=1){acc--;second()}}
function note(g,p,u){const r=RATE[g]||(RATE[g]={p:0,u:0});r.p+=p;r.u+=u}
let decay=0;
function rate(g){const r=RATE[g];return r?[r.p/WIN()*60,r.u/WIN()*60]:[0,0]}
const WIN=()=>Math.min(60,Math.max(10,decay));
function second(){decay++;for(const g in RATE){RATE[g].p*=1-1/60;RATE[g].u*=1-1/60}
  gefahr();WET=wetter();const jz=jahr().i,DK=S.b.filter(b=>b.k=='denkmal'&&b.con);if(S.jz!=null&&S.jz!=jz)say(['Der Frühling ist da. Felder tragen wieder gut.','Es ist Sommer. Solarparks liefern am meisten Strom.','Es ist Herbst: Erntezeit! Kornfarmen bringen 40 % mehr.','Der Winter kommt. Kornfarmen bringen nur noch 45 %, lege Vorräte an.'][jz],jz==3?'':'goal');if(S.jz!=null&&S.jz!=jz&&S.era&&!festWarum(festJetzt()))say(FEST[festJetzt()].name+': Du kannst jetzt feiern. Tippe oben auf die Jahreszeit.','tech');S.jz=jz;if(WET.regen>.5)for(const b of S.b)if(b.fire>8){b.fire=0;say('Der Regen hat das Feuer gelöscht.','goal')}
  for(const c of VT.values()){c.ew=0;c.st1=0}const fe=festAn();if(S.fest&&!fe){say(FEST[S.fest.k].name+' ist vorbei. Schön war es!');S.fest=null;dirty=true}let hs=0,hh=0,gb=0,pop=0,jobs=heer().n,up=heer().k*.6+kriegs().length*4*Math.max(1,S.era),tax=0,gen=0,use=0,sci=0;const C=cap();
  for(const b of S.b){const d=B[b.k];if(b.k=='haus')continue;if(!b.con||b.fire)continue;jobs+=d.j;up+=d.u;if(d.glaube)gb+=d.glaube;if(d.power&&(!d.in||b.on))gen+=d.power*(b.k=='solar'?JSONNE[jz]*(1-.5*Math.max(WET.regen,WET.schnee,WET.nebel)):b.k=='wind'?JWIND[jz]*(1+.3*WET.gewitter):b.k=='wasser'?FLK[jz]*(1+.2*WET.regen):1)}gen=Math.round(gen);
  if(idea('robo'))jobs=Math.ceil(jobs*.7);if(idea('gruen'))gen=Math.round(gen*1.3);
  for(const b of S.b){if(B[b.k].watt&&b.con)use+=B[b.k].watt;if(b.k=='haus'&&b.lv==6)use+=3}
  S.pw=use?Math.min(1,gen/use):1;S.gen=gen;S.use=use;S.load=gen?Math.max(.1,Math.min(1,use/gen)):1;
  for(const b of S.b){if(b.k!='haus'||b.fire)continue;const L=LV[b.lv],M=[];if(!b.con){b.miss=['weg'];b.pop=Math.max(0,b.pop-.2);pop+=b.pop;continue}
    const kf=kauft(b),vr=kf?b.vor:S.stock;if(kf&&!b.shop){if(b.ruh>0)b.ruh--;else{const n=bedarf(b);if(Object.keys(L.need).some(g=>(vr[g]||0)<n[g]*b.pop/60*35))losgehen(b)}}
    for(const g in L.need){const q=L.need[g]*b.pop/60,ok=(vr[g]||0)>=q;if(ok){vr[g]-=q;if(!kf)note(g,0,q)}b.sat[g]=(b.sat[g]??1)*.93+(ok?.07:0);if(b.sat[g]<.5)M.push(g)}
    for(const s of L.sv)if(!b.sv[s])M.push(s);if(L.watt&&S.pw<.8)M.push('strom');if(segen('fest')||fe)M.length=0;hs++;if(b.heilig)hh++;
    if(M.length){b.dn++;b.up=0;const lo=b.lv==1?1:LV[b.lv-1].cap;if(b.pop>lo)b.pop=Math.max(lo,b.pop-.1);if(b.dn>50&&b.lv>1){b.lv--;b.dn=0;b.sat={};b.pop=Math.min(b.pop,LV[b.lv].cap);dirty=true}b.miss=M}
    else{b.dn=0;if(b.pop<L.cap)b.pop=Math.min(L.cap,b.pop+.22);b.miss=[];const X=LV[b.lv+1];
      if(X&&X.e<=S.era&&b.pop>=L.cap-.5){const m=Object.keys(X.need).filter(g=>S.stock[g]<6).concat(X.sv.filter(s=>!b.sv[s]));if(X.watt&&S.gen<S.use+3)m.push('strom');b.want=m;if(!m.length){if(++b.up>7){b.lv++;b.up=0;b.sat={};dirty=true;if(b.lv==3)b.vor={};b.pop+=1;b.pf=1}}else b.up=0}else b.want=null}
    pop+=b.pop;b.lux=0;for(const g in LUX)if(b.lv>=LUX[g]){const q=.02*b.pop/60;if((vr[g]||0)>=q){vr[g]-=q;if(!kf)note(g,0,q);b.lux++}}const c=teil(b);let v=1;if(c){c.ew+=b.pop;v+=.05*(c.stu||0)+(c.netz?.05:0)+(c.bahn?.1:0)+(c.fok=='wohnen'?.15:0)}if(DK.length){b.schoen=DK.some(d=>dist(d,b)<=radius('denkmal'))?1:0;if(b.schoen)v+=.1}else b.schoen=0;if(b.nass){v*=.25;b.pop=Math.max(1,b.pop-.05)}const t1=b.pop*LV[b.lv].tax*(1+.12*b.lux)*v;if(c)c.st1+=t1;tax+=t1}
  for(const c of VT.values()){let n=c.stu||0;while(n<3&&c.ew>=STUFE[n+1][1])n++;if(n>(c.stu||0)){c.stu=n;say(c.name+' wächst zum '+STUFE[n][0]+' heran: +'+n*5+' % Steuern und mehr Lagerplatz.','goal')}else if(n<=(c.stu||0)&&c.stu>0&&c.ew<STUFE[c.stu][1]*.7){c.stu--;dirty=true}}
  S.pop=Math.floor(pop+.01);S.jobs=jobs;S.work=Math.floor(pop*(idea('recht')?.68:.58));S.lab=jobs?Math.min(1,S.work/jobs):1;
  if(fe)tax*=1.25;tax*=1+(idea('handel')?.2:0)+(idea('bank')?.25:0)+(S.b.some(b=>b.k=='dom'&&b.con)?.15:0);S.fromm=hs?hh/hs:0;S.gbr=gb;S.glaube=Math.min(200,S.glaube+gb/60);if(S.rel=='herd')tax*=1+.12*S.fromm;S.inc=tax+12-up+(S.fahr=fahrgeld());S.gold+=S.inc/60;
  for(const b of S.b)if(B[b.k].sci&&b.con)sci+=B[b.k].sci*S.lab*(B[b.k].watt?S.pw:1)*(schwer(b,'wissen')?1.2:1);sci+=3+pop*.12;sci*=1+(idea('philo')?.3:0)+(has('druck')?.25:0)+(idea('offen')?.4:0)+(S.rel=='weis'?.2*S.fromm:0);S.scir=sci;
  const lim=S.cur?1e9:T_avg();S.sci=Math.min(lim,S.sci+sci/60);if(S.cur&&S.sci>=T[S.cur][1]){S.sci-=T[S.cur][1];S.techs[S.cur]=1;say('Erforscht: '+T[S.cur][2]+'. '+T[S.cur][3]+'.','tech');S.cur=null;refresh()}
  if(S.stock.holz<15&&S.t%6<1)S.stock.holz++;
  if(S.era>=1&&!segen('regen')&&WET.regen<.3&&WET.schnee<.3&&Math.random()<(jz==1?.005:.003)){const l=S.b.filter(b=>b.k!='zentrum'&&b.k!='neben'&&b.k!='brunnen'&&b.k!='wasser'&&b.k!='hafen'&&b.k!='posten'&&b.is<0&&!b.fire&&!S.b.some(s=>(s.k=='brunnen'||s.k=='wache'||s.k=='neben')&&s.con&&dist(s,b)<=radius(s.k)));const b=l[Math.random()*l.length|0];if(b){b.fire=1;b.car=null;say('Feuer! '+B[b.k].name+' brennt. Tippe darauf, um zu löschen.','fire')}}
  const g=GOAL[S.goal];if(g&&g[1]()){S.goal++;S.gold+=g[2];say('Ziel erreicht: +'+g[2]+' Gold','goal')}
  if(!S.won&&S.b.some(b=>b.k=='fusion'&&b.con)){S.won=true;say('win','win')}}
const T_avg=()=>[20,60,150,350,700][S.era];
function trade(g,n){const f=idea('fern')?1.1:.85,p=PRICE[g];if(n>0){const c=p*n*(idea('fern')?1.3:1.6);if(S.gold<c||S.stock[g]+n>cap())return false;S.gold-=c;S.stock[g]+=n}else{if(S.stock[g]<-n)return false;S.stock[g]+=n;S.gold+=p*-n*.5*f/.85}return true}
// ---- Einkaufen: Häuser ab Stufe 3 leben aus der eigenen Vorratskammer
const kauft=b=>b.lv>=3&&!S.alt,MEN=110;
const bedarf=b=>{const o={...LV[b.lv].need};for(const g in LUX)if(b.lv>=LUX[g])o[g]=.02;return o};
function losgehen(b){if(b.shop||!b.sv.markt||b.mg==null)return;const p=[b.mg];let q=b.mg;while(MX[q]>=0){q=MX[q];p.push(q)}b.shop={p,d:0,back:0,got:{}}}
function einkauf(b,dt){const s=b.shop,L=s.p.length-1;s.d+=dt*1.5;if(!s.back&&s.d>=L){s.back=1;const n=bedarf(b);for(const g in n){const w=n[g]*b.pop/60*MEN-(b.vor[g]||0),t=Math.min(Math.max(0,w),S.stock[g]);if(t>0){S.stock[g]-=t;note(g,0,t);s.got[g]=t}}}if(s.d>=2*L+.5){for(const g in s.got)b.vor[g]=(b.vor[g]||0)+s.got[g];b.shop=null;b.ruh=6}}
// ---- Religion
const GOTT={sonne:['Sonnengott','Sammler und Kornfarmen bis +25 %'],flut:['Meeresgöttin','Schiffe und Fischer bis +40 %'],berg:['Berggeist','Steinbrüche und Minen bis +30 %'],herd:['Göttin des Herdes','Steuern bis +12 %'],weis:['Göttin der Weisheit','Wissen bis +20 %']};
const SEGEN={regen:['Regensegen',30,300,'Löscht alle Brände und schützt 5 Minuten vor Feuer'],ernte:['Erntesegen',40,180,'Nahrung und Korn wachsen 3 Minuten lang doppelt'],fleiss:['Segen des Fleißes',60,180,'Alle Betriebe +30 % für 3 Minuten'],fest:['Großes Fest',70,120,'Alle Häuser gelten 2 Minuten als voll versorgt'],licht:['Erleuchtung',80,0,'Sofort so viel Wissen wie sonst in 3 Minuten']};
const segen=k=>S.segen[k]>S.t;
function glauben(k){if(!GOTT[k]||S.rel==k)return false;if(S.rel){if(S.glaube<60)return false;S.glaube-=60}S.rel=k;return true}
function segnen(k){const s=SEGEN[k];if(!s||!S.rel||S.glaube<s[1])return false;S.glaube-=s[1];if(k=='licht')S.sci+=(S.scir||3)*3;else S.segen[k]=S.t+s[2];if(k=='regen')for(const b of S.b)b.fire=0;return true}
// ---- Schiffe
const SHIP=[null,['Galeere',20,7,{holz:30,gold:150}],['Kogge',40,8.4,{holz:40,tuch:10,gold:400}],['Dampfer',70,11.5,{stahl:20,holz:20,gold:1200}],['Frachter',120,14,{stahl:40,gold:2500}]];
const FLOTTE=24,SETTLE={holz:30,stein:20,gold:200},SIEDEL={holz:80,stein:60,nahrung:40,gold:600},sPreis=i=>S.isl[i].gr?SIEDEL:SETTLE;const shipType=()=>SHIP[Math.max(1,S.era)];
const harbour=()=>S.b.find(b=>b.k=='hafen'&&b.con&&b.quay>=0);
function seaPath(a,z){const d=new Int32Array(N*N).fill(-1),w=o=>S.T[o]==2&&(o==a||o==z||!RD[o]&&!RL[o]),q=[z];d[z]=z;for(let h=0;h<q.length&&d[a]<0;h++){const p=q[h],x=p%N,y=p/N|0;for(const[i,j]of[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){const X=x+i,Y=y+j,o=id(X,Y);if(inM(X,Y)&&d[o]<0&&w(o)&&(!i||!j||w(id(x+i,y))&&w(id(x,y+j)))){d[o]=p;q.push(o)}}}
  if(d[a]<0)return null;const r=[a];while(r[r.length-1]!=z)r.push(d[r[r.length-1]]);let c=r.map(p=>[p%N+.5,(p/N|0)+.5]);for(let k=0;k<6;k++)c=c.map((p,i)=>i&&i<c.length-1?[(c[i-1][0]+2*p[0]+c[i+1][0])/4,(c[i-1][1]+2*p[1]+c[i+1][1])/4]:p);return c}
// Beste Stelle für einen Außenposten: frei, am Meer, nah am Heimathafen
function landing(i){const I=S.isl[i],h=harbour(),n=I.gr?3:2;if(!h)return null;return landen(i,n,h)}
// Größtes zusammenhängendes Stück einer Insel, damit niemand auf einem Felsen im Meer landet
function festland(I){let b=[];const da=new Uint8Array(N*N),Q=I.R+4;for(let y=-Q;y<=Q;y+=5)for(let x=-Q;x<=Q;x+=5){if(!inM(I.x+x,I.y+y))continue;const o=id(I.x+x,I.y+y);if(NASS(S.T[o])||da[o])continue;const q=[o];da[o]=1;for(let h=0;h<q.length;h++){const X=q[h]%N,Y=q[h]/N|0;for(const[u,v]of D4)if(inM(X+u,Y+v)){const p=id(X+u,Y+v);if(!da[p]&&S.T[p]!=2){da[p]=1;q.push(p)}}}if(q.length>b.length)b=q}const f=new Uint8Array(N*N);for(const o of b)f[o]=1;return f}
function landen(i,n,h){const FE=S.isl[i].gr?festland(S.isl[i]):null,I=S.isl[i],H=[h.quay%N,h.quay/N|0];let best=null,bs=1e9;const Q=Math.ceil(I.R+5);for(let y=I.y-Q;y<=I.y+Q;y++)for(let x=I.x-Q;x<=I.x+Q;x++){if(!inM(x,y)||!inM(x+n,y+n)||islOf(x,y)!=i||FE&&!FE[id(x,y)])continue;let ok=1;for(let j=0;j<n&&ok;j++)for(let k=0;k<n;k++){const o=id(x+k,y+j);if(ZU(S.T[o])||BM[o]||RD[o])ok=0}if(!ok)continue;const q=quay(x,y,n);if(q<0)continue;const land=ring(x,y,n).filter(o=>WIESE(S.T[o])).length;const s=Math.hypot(x-H[0],y-H[1])-land*2;if(land>2&&s<bs){bs=s;best=[x,y,q]}}return best}
function siedeln(x,y){const b=addB('neben',x,y);refresh();for(const o of ring(x,y,3))if(WIESE(S.T[o])&&!BM[o]&&!RD[o]){S.roads.push(o);S.T[o]=0}refresh();return b}
const handel=()=>S.ships.filter(s=>!s.kr),kriegs=()=>S.ships.filter(s=>s.kr);
function buildShip(){const t=shipType();if(!harbour()||lack(t[3]).length||handel().length>=FLOTTE)return false;pay(t[3]);S.ships.push({i:S.nid++,m:'idle',is:-1,cargo:{},d:0});return true}
// ---- Militär: Soldaten aus der Kaserne, Kriegsschiffe aus dem Hafen
const UNIT=[null,['Speerträger',1,{holz:8,nahrung:6,gold:30},12],['Ritter',2,{werkzeug:4,tuch:2,gold:80},16],['Grenadier',4,{stahl:4,tuch:3,gold:180},20],['Infanterist',8,{stahl:6,elektronik:1,gold:400},24]];
const KRIEG=[null,['Kriegsgaleere',8,{holz:50,gold:300}],['Fregatte',14,{holz:70,tuch:20,werkzeug:8,gold:800}],['Panzerkreuzer',24,{stahl:45,kohle:20,gold:2200}],['Zerstörer',40,{stahl:70,elektronik:8,gold:4500}]];
const KFLOTTE=12,LADE=10,KPLATZ=20,krTyp=()=>KRIEG[Math.max(1,S.era)];
const heer=()=>{let n=0,k=0;for(let e=1;e<5;e++){const a=S.arm[e]||0;n+=a;k+=a*UNIT[e][1]}return{n,k}};
const kPlatz=()=>S.b.filter(b=>b.k=='kaserne'&&b.con).length*KPLATZ,inAusb=()=>S.b.reduce((s,b)=>s+(b.k=='kaserne'?(b.q||[]).length:0),0);
function ausbilden(b,e){const u=UNIT[e];if(!u||e>S.era)return'Diese Einheit gibt es noch nicht';if(!b.con)return'Die Kaserne braucht einen Weg';if(heer().n+inAusb()>=kPlatz())return'Alle Kasernen sind voll: Baue eine weitere';const l=lack(u[2]);if(l.length)return'Es fehlt: '+l.map(g=>g=='gold'?'Gold':G[g]).join(', ');pay(u[2]);(b.q=b.q||[]).push(e);return''}
function buildKr(){const t=krTyp();if(!has('krieg'))return'Erforsche zuerst die Kriegskunst';if(!harbour())return'Dafür brauchst du einen Hafen';if(kriegs().length>=KFLOTTE)return'Mehr als '+KFLOTTE+' Kriegsschiffe gehen nicht';const l=lack(t[2]);if(l.length)return'Es fehlt: '+l.map(g=>g=='gold'?'Gold':G[g]).join(', ');pay(t[2]);S.ships.push({i:S.nid++,m:'idle',is:-1,cargo:{},d:0,kr:1});return''}
// ---- Piraten: Festung und Hütten auf der Totenkopfinsel, dazu Kaperfahrten gegen Handelsschiffe
let PM=null,RAID=null,ZUG=null;
const pInsel=()=>S.isl.findIndex(i=>i.pi),pZiel=()=>18+14*S.era;
const zufT=(x,y)=>(Math.imul(x*7919^y*104729,2654435761)>>>9);
function piratInit(){if(!SEA)refresh();const i=pInsel();if(i<0){S.pir={aus:1};PM=null;return}S.pir=S.pir||{n:18,next:S.t+420,aus:0,ruhe:0};if(S.pir.aus)return PM=null;const L=landen(i,3,{quay:id(N/2,N/2)});if(!L){S.pir.aus=1;return}const I=S.isl[i];S.pir.f=[L[0],L[1]];S.pir.quay=L[2];PM=new Uint8Array(N*N);const mk=(x,y,n)=>{for(let j=0;j<n;j++)for(let k=0;k<n;k++)PM[id(x+k,y+j)]=1};mk(L[0],L[1],3);for(let y=-11;y<12;y++)for(let x=-11;x<12;x++){const X=L[0]+1+x,Y=L[1]+1+y;if(inM(X,Y)&&BAUM(S.T[id(X,Y)])&&Math.hypot(x,y)<10.5-(zufT(X,Y)%5)*.6)S.T[id(X,Y)]=0}S.pir.h=[];const r=rng(S.seed+5);
  for(let k=0;k<400&&S.pir.h.length<9;k++){const x=L[0]+Math.round((r()-.5)*22),y=L[1]+Math.round((r()-.5)*22);let ok=1;for(let j=-1;j<3&&ok;j++)for(let q=-1;q<3;q++){const o=id(x+q,y+j);if(ZU(S.T[o])||PM[o]||ISL[o]!=i){ok=0;break}}if(!ok)continue;mk(x,y,2);S.pir.h.push([x,y,S.pir.h.length&1])}}
const aufSee=()=>S.ships.filter(s=>!s.kr&&s.p&&!(s.wait>0)&&s.d>Math.min(14,s.p.length*.25)&&s.d<s.p.length-9);
// Kriegsschiffe im Hafen begleiten Handelsschiffe, je eines eines
function geleit(){const k=ZUG?kriegs().filter(s=>!s.zug):kriegs(),h=S.ships.filter(s=>!s.kr&&s.p&&!s.leck),m=new Map;k.filter(s=>!(s.leck>S.t)).forEach((s,i)=>{if(h[i])m.set(h[i].i,s)});return m}
const ort=s=>{const m=s.p.length-1,d=Math.max(0,Math.min(m,s.d)),i=Math.max(0,Math.min(m-1,d|0)),f=d-i,a=s.p[i],b=s.p[i+1]||a;return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]};
function kapern(){const l=aufSee();if(!l.length)return false;const g=geleit(),frei=l.filter(s=>!g.has(s.i)),z=frei.length&&Math.random()<.6?frei[Math.random()*frei.length|0]:l[Math.random()*l.length|0];const h=S.b.find(b=>b.i==z.hi)||harbour(),p=jagd(S.pir.quay,z);if(!p||p.length>420)return false;RAID={p,d:0,z:z.i,ph:'jagd',t:0,neu:0};return true}
function jagd(von,z){const m=z.p.length-1,q=z.p[Math.max(0,Math.min(m,Math.round(z.d+(z.back?-1:1)*4)))];return seaPath(von,id(q[0]|0,q[1]|0))}
function piraten(dt){const P=S.pir;if(!P||P.aus)return;if(!S.pau&&!P.ruhe){const z=pZiel();if(P.n<z&&!ZUG)P.n=Math.min(z,P.n+dt/14)}
  if(!RAID){if(!S.pau&&S.era&&S.t>P.next&&!stuermt()&&!ZUG){if(kapern()){say('Piraten! Ein Schiff mit schwarzer Flagge ist auf Kaperfahrt.','bad');P.next=S.t+420+Math.random()*420}else P.next=S.t+20}return}
  const R=RAID;R.t+=dt;const z=S.ships.find(s=>s.i==R.z);
  if(R.ph=='jagd'){R.d=Math.min(R.p.length-1,R.d+dt*shipType()[2]*2);const a=ort(R);if(!z||!z.p||R.t>220||z.d<3&&z.back){R.ph='heim';say('Das Piratenschiff hat seine Beute verloren und dreht ab.')}else{const b=ort(z);if(Math.hypot(a[0]-b[0],a[1]-b[1])<3.2){R.ph='kampf';R.t=0;R.g=geleit().get(z.i)||null;z.wait=Math.max(z.wait||0,7);R.o=b}else if((R.neu+=dt)>3||R.d>=R.p.length-1.5){R.neu=0;const p=jagd(id(a[0]|0,a[1]|0),z);if(p){R.p=p;R.d=0}else R.ph='heim'}}}
  else if(R.ph=='kampf'){if(z&&z.wait<1&&R.t<6)z.wait=1;if(R.t>6){const v=8+S.era*6;if(R.g&&S.ships.includes(R.g)){const k=krTyp()[1]*(1+.15*(kriegs().length-1));if(Math.random()<k*1.6/(k*1.6+v)){const g=80+90*S.era;S.gold+=g;P.n=Math.max(4,P.n-4);RAID=null;say('Dein Kriegsschiff hat die Piraten versenkt! Beute: '+g+' Gold.','goal');return}R.g.leck=S.t+90;say('Die Piraten haben dein Kriegsschiff beschädigt. Es fällt für anderthalb Minuten aus.','bad')}
      if(z){const n=Math.floor(Object.values(z.cargo||{}).reduce((a,b)=>a+b,0)),g=Math.min(Math.max(0,Math.floor(S.gold*.03)),60+60*S.era);z.cargo={};z.leck=1;S.gold-=g;say('Piraten haben ein Schiff geplündert: '+(n?n+' Waren und ':'')+g+' Gold sind weg. Kriegsschiffe begleiten deine Händler.','bad')}R.ph='heim'}}
  if(R.ph=='heim'&&!R.h){R.h=1;const a=R.o||ort(R),p=seaPath(id(a[0]|0,a[1]|0),P.quay);if(!p){RAID=null;return}R.p=p;R.d=0}else if(R.ph=='heim'){R.d+=dt*shipType()[2]*1.2;if(R.d>=R.p.length-1)RAID=null}}
// Angriff auf die Festung: n Kriegsschiffe tragen je zehn Soldaten
function angriffWarum(){const P=S.pir;if(!P||P.aus)return'Die Piraten sind besiegt';if(ZUG)return'Deine Flotte ist schon unterwegs';if(S.isl[pInsel()].st<1)return'Erkunde zuerst die Totenkopfinsel';if(!harbour())return'Dafür brauchst du einen Hafen';const k=kriegs().filter(s=>!(s.leck>S.t)).length;if(!k)return'Du brauchst mindestens ein Kriegsschiff';if(!heer().n)return'Du brauchst Soldaten';if(stuermt())return'Bei Sturm läuft keine Flotte aus';return''}
function truppe(){const k=kriegs().filter(s=>!(s.leck>S.t)).length;let p=k*LADE;const a={};let f=0,n=0;for(let e=4;e>0;e--){const m=Math.min(p,S.arm[e]||0);if(m)a[e]=m;p-=m;n+=m;f+=m*UNIT[e][1]}return{a,n,f:f+k*krTyp()[1]*.15,k}}
function angriff(){const w=angriffWarum();if(w)return w;const p=seaPath(harbour().quay,S.pir.quay);if(!p)return'Kein Seeweg';const t=truppe();for(const s of kriegs())s.zug=s.leck>S.t?0:1;ZUG={p,d:0,ph:'hin',a:t.a,n0:t.n,n:t.n,f:t.f,f0:t.f,k:t.k,t:0};say('Die Flotte läuft aus: '+t.n+' Soldaten auf '+t.k+(t.k==1?' Schiff.':' Schiffen.'));return''}
function feldzug(dt){const Z=ZUG;if(!Z)return;Z.t+=dt;const v=shipType()[2]*1.15,P=S.pir;
  if(Z.ph=='hin'){Z.d+=dt*v;if(Z.d>=Z.p.length-3){Z.d=Z.p.length-3;Z.ph='kampf';Z.t=0;Z.v=Z.v0=Math.max(4,P.n);Z.l=.9+Math.random()*.2;RAID=null;say('Landung auf der Totenkopfinsel! Der Kampf um die Festung beginnt.','bad')}}
  else if(Z.ph=='kampf'){if(Z.t<6)return;const a=Z.f,b=Z.v;const w=.024*(1+Z.t/22);Z.v=Math.max(0,b-a*w*Z.l*(.7+Math.random()*.6)*dt);Z.f=Math.max(0,a-b*w/Z.l*(.7+Math.random()*.6)*dt);Z.n=Math.ceil(Z.n0*Math.max(0,Z.f/Z.f0));
    if(Z.v<=.5||Z.f<Z.f0*.12){const sieg=Z.v<=.5,q=sieg?Math.max(.15,Z.f/Z.f0):.12;let tot=0;for(const e in Z.a){const w=Math.min(Z.a[e],Math.round(Z.a[e]*(1-q)));S.arm[e]-=w;tot+=w}Z.n=Z.n0-tot;
      if(sieg){const g=1200+900*S.era,i=pInsel(),f=P.f;S.gold+=g;P.aus=1;P.n=0;PM=null;S.isl[i].st=2;const b=siedeln(f[0],f[1]);b.name='Freihafen';refresh();for(const k of['gewuerz','wein','werkzeug'])S.stock[k]=Math.min(Math.max(cap(),S.stock[k]),S.stock[k]+30);say('Sieg! Die Totenkopfinsel gehört dir. Beute: '+g+' Gold. '+(tot?tot+(tot==1?' Soldat ist':' Soldaten sind')+' gefallen. ':'')+'Baue sie als Freihafen aus.','goal')}
      else{P.n=Math.max(4,Z.v);P.next=S.t+420;say('Der Angriff ist gescheitert, '+tot+(tot==1?' Soldat ist':' Soldaten sind')+' gefallen. Die Piraten sind geschwächt, erholen sich aber langsam.','bad')}
      Z.ph='heim';Z.t=0;dirty=true}}
  else{Z.d-=dt*v;if(Z.d<=0){ZUG=null;for(const s of kriegs())s.zug=0;say('Die Flotte ist zurück im Hafen.')}}}
function militaer(dt){for(const b of S.b)if(b.k=='kaserne'&&b.q&&b.q.length&&b.con){b.qp=(b.qp||0)+dt/UNIT[b.q[0]][3];if(b.qp>=1){b.qp=0;const e=b.q.shift();S.arm[e]=(S.arm[e]||0)+1}}piraten(dt);feldzug(dt)}
function mission(s,m,i){const h=harbour();if(!h||s.m!='idle'&&s.m!='route')return'Kein freies Schiff';if(s.m=='route'&&s.p)return'Schiff ist noch unterwegs';const I=S.isl[i],L=landing(i);let q=L&&L[2];if(m=='route'){const p=post(i);if(!p)return'Dort gibt es noch keine Kolonie';q=p.quay}if(q==null||q<0)return'Keine Landestelle gefunden';if(m=='settle'){if(I.pi)return'Die Insel gehört den Piraten';const k=sPreis(i);if(lack(k).length)return'Es fehlt: '+lack(k).map(g=>g=='gold'?'Gold':G[g]).join(', ');pay(k)}
  const p=seaPath(h.quay,q);if(!p){if(m=='settle')pay(sPreis(i),-1);return'Kein Seeweg'}Object.assign(s,{m,is:i,p,d:0,back:0,wait:0,L});return''}
function sail(dt){const t=shipType(),h=harbour();for(const s of S.ships){if(s.m=='idle'||s.kr)continue;if(!s.p){if(stuermt())continue;if(s.m=='route'){const e=h&&mission(s,'route',s.is);if(e||!h){if(!post(s.is))s.m='idle'}}else s.m='idle';continue}
    if(stuermt()&&(s.d<1||s.wait>0||s.d>=s.p.length-1&&s.back))continue;if(s.wait>0){s.wait-=dt;continue}if(stuermt()&&!s.pr&&Math.random()<dt/45){s.pr=1;if(sicher(s)){if(S.rat!=1){S.rat=1;say('Der Leuchtturm weist einem Schiff den Weg durch den Sturm.','goal')}}else{s.leck=1;const n=Object.values(s.cargo||{}).reduce((a,b)=>a+b,0);s.cargo={};say('Ein Schiff ist leckgeschlagen'+(n>=1?' und hat seine Ladung verloren':'')+'. Es kehrt langsam heim. Ein Leuchtturm in der Nähe hätte geholfen.','bad')}}s.d+=dt*t[2]*(s.leck?.6:1)*(stuermt()?.55:1)*(S.rel=='flut'?1+.4*S.fromm:1)*(s.back?-1:1);
    if(!s.back&&s.d>=s.p.length-1){s.d=s.p.length-1;s.back=1;s.wait=3;const I=S.isl[s.is];
      if(s.m=='explore'&&!I.st){I.st=1;say(I.pi?'Die Totenkopfinsel ist entdeckt: Hier hausen die Piraten!':'Neue Insel entdeckt: '+iName(I)+'. '+(I.gr?INSEL[I.g][1]+'. Platz für eine ganze Stadt!':'Hier gibt es '+INSEL[I.g][1]+'.'),I.pi?'bad':'tech');dirty=true}
      if(s.m=='settle'&&I.st<2&&I.gr){const L=landing(s.is);if(L){I.st=2;siedeln(L[0],L[1]);say('Siedlung '+iName(I)+' gegründet! Hier kannst du alles bauen wie zu Hause, das Lager teilt ihr euch.','goal')}else for(const g in SIEDEL)g=='gold'?S.gold+=SIEDEL[g]:S.stock[g]+=SIEDEL[g]}
      else if(s.m=='settle'&&I.st<2){const L=landing(s.is);if(L){I.st=2;const b=addB('posten',L[0],L[1]);refresh();for(const o of ring(b.x,b.y,2))if(WIESE(S.T[o])&&!BM[o]){S.roads.push(o);S.T[o]=0}refresh();say('Kolonie '+iName(I)+' gegründet. Baue dort Betriebe am Weg des Außenpostens.','goal')}else{for(const g in SETTLE)g=='gold'?S.gold+=SETTLE[g]:S.stock[g]+=SETTLE[g]}}
      if(s.m=='route'&&!I.gr){const p=post(s.is);let r=t[1];if(p){const a=Object.keys(p.hold).filter(g=>p.hold[g]>=1&&S.stock[g]<cap()).sort((x,y)=>S.stock[x]-S.stock[y]);for(const g of a){const n=Math.min(r,Math.floor(p.hold[g]),Math.max(0,Math.ceil(cap()-S.stock[g])));p.hold[g]-=n;r-=n;if(n)s.cargo[g]=(s.cargo[g]||0)+n;if(!r)break}}}}
    else if(s.back&&s.d<=0){s.d=0;s.back=0;for(const g in s.cargo){const n=Math.min(s.cargo[g],Math.max(0,cap()-S.stock[g]));S.stock[g]+=n;note(g,n,0)}s.cargo={};s.wait=3;if(s.leck){s.leck=0;s.wait=20;S.stock.holz=Math.max(0,S.stock.holz-10);say('Das beschädigte Schiff wird im Hafen repariert: 10 Holz.')}if(s.stop){s.stop=0;s.m='idle';s.p=null}else if(s.m!='route'){if(S.isl[s.is].st>1){s.m='route';s.p=null}else{s.m='idle';s.p=null}}else s.p=null}}}
const PERS=['q','qp','schlick','war','name','stu','fok','hold','vor','i','k','x','y','prog','buf','on','fire','lv','pop','sat','up','dn','v'];
function save(){return JSON.stringify({...S,gleis:S.gleis.map(l=>({i:l.i,a:l.a,b:l.b,p:l.p})),flut:S.flut||null,sturm:S.sturm||0,ships:S.ships.map(s=>({i:s.i,m:s.m=='route'?'route':'idle',is:s.is,cargo:s.cargo,kr:s.kr})),T:S.T.map(t=>t.toString(36)).join('').replace(/(.)\1{4,}/g,(m,c)=>c+'('+m.length.toString(36)+')'),b:S.b.map(b=>Object.fromEntries(PERS.filter(k=>b[k]!==undefined).map(k=>[k,b[k]])))})}
// Ältere Welten (v1 64, v2 128, v3 192, v4 256 Felder) kommen mittig in die neue: Heimat wächst, Kolonien rücken nach außen
function load(s){const o=typeof s=='string'?JSON.parse(s):s,num=(v,d=0)=>Number.isFinite(+v)?+v:d,V=o.v,A={1:64,2:128,3:192,4:256,5:384,6:384,7:384,8:384,9:N}[V];if(!A)throw 0;const sh=(N-A)/2,TT=String(o.T).replace(/(.)\(([0-9a-z]{1,4})\)/g,(m,c,n)=>c.repeat(Math.min(N*N,parseInt(n,36))));if(TT.length!=A*A||/[^0-9ab]/.test(TT))throw 0;
  const seed=num(o.seed),T0=new Array(N*N).fill(2);let isl,bg,mp=(x,y)=>[x+sh,y+sh];const insO=(q,g,d)=>({x:(num(q.x)|0)+sh,y:(num(q.y)|0)+sh,R:num(q.R,14),g:INSEL[q.g]?q.g:g,st:Math.max(0,Math.min(2,num(q.st)|0))});
  bg=(o.berge||[]).map(b=>({x:(num(b.x)|0)+sh,y:(num(b.y)|0)+sh,n:[6,8,10].includes(b.n)?b.n:6,v:num(b.v)&1})).filter(b=>inM(b.x,b.y)&&inM(b.x+b.n-1,b.y+b.n-1));
  if(V>=5){[...TT].forEach((c,i)=>T0[id(i%A+sh,(i/A|0)+sh)]=parseInt(c,36));isl=(o.isl||[]).slice(0,V>8?30:20).map(q=>{const I=insO(q,'tann');if(q.gr)I.gr=1;if(q.pi)I.pi=1;return I})}
  else{const O=new Uint8Array(N*N).fill(2);[...TT].forEach((c,i)=>O[id(i%A+sh,(i/A|0)+sh)]=parseInt(c,36));let alt=[];const half=V==1||V==2?32:(num(o.box?.[1],A/2+64)-num(o.box?.[0],A/2-64))/2;
    if(V==2){const r=rng(seed^0x5bd1e995),k=mische(['wein','gewuerz','kaffee','kupfer'],r);alt=[[21,21],[106,21],[21,106],[106,106]].map(([x,y],i)=>({x:Math.round(x+(r()-.5)*5)+sh,y:Math.round(y+(r()-.5)*5)+sh,R:17,g:k[i],st:Math.max(0,Math.min(2,num(o.isl?.[i]?.st)|0))}))}else if(V>2)alt=(o.isl||[]).slice(0,12).map(q=>insO(q,'tann'));
    isl=inseln(seed);const zu=(x,y)=>alt.findIndex(i=>{const d=Math.hypot(x-i.x,y-i.y);return d<i.R+6&&!(d>i.R&&Math.hypot(x-N/2,y-N/2)<half)}),V0=alt.map((a,i)=>[isl[i].x-a.x,isl[i].y-a.y]);alt.forEach((a,i)=>Object.assign(isl[i],{R:a.R,g:a.g,st:a.st}));
    const ruck=(x,y)=>{const z=zu(x,y);return z<0?[x,y]:[x+V0[z][0],y+V0[z][1]]};mp=(x,y)=>ruck(x+sh,y+sh);bg=bg.map(b=>{const c=b.n>>1,[x,y]=ruck(b.x+c,b.y+c);return{...b,x:x-c,y:y-c}});
    const See=flood([0],p=>O[p]==2)[0],fest=new Uint8Array(N*N),Z=new Int8Array(N*N);for(let y=0;y<N;y++)for(let x=0;x<N;x++){const q=id(x,y);Z[q]=zu(x,y);if(Z[q]<0&&See[q]<0&&!isl.some(i=>Math.hypot(x-i.x,y-i.y)<i.R+6)){fest[q]=1;T0[q]=O[q]}}
    for(let y=0;y<N;y++)for(let x=0;x<N;x++){const q=id(x,y);if(Z[q]>=0&&O[q]!=2){const[a,b]=ruck(x,y);if(inM(a,b))T0[id(a,b)]=O[q]}}
    const W=[],H=[];for(const b of o.b||[]){const d=Object.hasOwn(B,b.k)&&B[b.k],x=(num(b.x)|0)+sh,y=(num(b.y)|0)+sh;if(!d||!inM(x,y)||Z[id(x,y)]>=0)continue;if(d.sea)H.push(ring(x,y,d.n).filter(p=>O[p]==2&&See[p]>=0));if(d.sea||String(d.site?.[0]).includes('2'))W.push([x+d.n/2,y+d.n/2])}
    wachsen(seed,T0,bg,O,q=>fest[q],W,H.filter(h=>h.length),half);for(const I of isl.slice(alt.length))insel(T0,seed,I,bg);eilande(T0,seed)}
  const n={fluss:[],v:9,arm:{},pir:null,pau:+!!o.pau,jfix:[0,1,2,3].includes(o.jfix)?o.jfix:null,wfix:+!!o.wfix,seed,box:[OF,OF+M],alt:V>2?+!!o.alt:1,isl,berge:bg,rel:GOTT[o.rel]?o.rel:null,glaube:num(o.glaube),fromm:0,segen:{},era:Math.max(0,Math.min(4,num(o.era)|0)),t:num(o.t),gold:num(o.gold),sci:num(o.sci),cur:T[o.cur]?o.cur:null,techs:{},ideas:[],stock:{},b:[],roads:[],ships:[],T:T0,goal:num(o.goal)|0,won:!!o.won,nid:num(o.nid,1),pop:num(o.pop),gen:0,use:0,lab:1,pw:1,gleis:[],fnr:Number.isInteger(o.fnr)?o.fnr:null,fest:o.fest&&FEST[o.fest.k]&&num(o.fest.bis)>num(o.t)?{k:o.fest.k,bis:Math.min(num(o.fest.bis),num(o.t)+FDAUER)}:null};
  if(V==1&&n.goal>=12)n.goal+=3;if(V<3&&n.goal>=9)n.goal+=2;if(V<6&&n.goal>=17)n.goal++;if(V<9&&n.goal>=18)n.goal+=n.goal>=23?2:1;for(const k in SEGEN)if(num(o.segen?.[k])>n.t)n.segen[k]=num(o.segen[k]);
  for(const t in T)if(o.techs?.[t])n.techs[t]=1;for(let e=1;e<5;e++)for(const i in IDEA[e])if(o.ideas?.includes(i))n.ideas.push(i);for(const g in G)n.stock[g]=num(o.stock?.[g]);n.deich=[...new Set((o.deich||[]).map(Number).filter(r=>r>=0&&r<A*A).map(r=>mp(r%A,r/A|0)).filter(p=>inM(...p)).map(p=>id(...p)))];n.gef=o.gef===0?0:1;for(const k of['fw','fj','sj'])if(Number.isInteger(o[k]))n[k]=o[k];n.flut=o.flut!=null&&num(o.flut)<=num(o.t)&&num(o.t)-num(o.flut)<FLD?num(o.flut):null;n.sturm=Math.min(num(o.sturm),num(o.t)+STD);n.roads=(o.roads||[]).map(Number).filter(r=>r>=0&&r<A*A).map(r=>mp(r%A,r/A|0)).filter(p=>inM(...p)).map(p=>id(...p));
  const waren=h=>{const q={};for(const g in G)if(num(h?.[g])>0)q[g]=num(h[g]);return q};
  for(const b of o.b||[]){if(!Object.hasOwn(B,b.k))continue;const[bx,by]=mp(num(b.x)|0,num(b.y)|0),q={i:num(b.i),k:b.k,x:bx,y:by,prog:num(b.prog),buf:num(b.buf),on:num(b.on),fire:num(b.fire)};if(!inM(q.x,q.y)||!inM(q.x+B[q.k].n-1,q.y+B[q.k].n-1))continue;if(b.k=='haus')Object.assign(q,{lv:Math.max(1,Math.min(6,num(b.lv,1)|0)),pop:num(b.pop),sat:{},vor:waren(b.vor),up:0,dn:0,miss:[],v:V<4?hausArt(q.x,q.y):(num(b.v)|0)%5});if(num(b.schlick)>num(o.t))q.schlick=num(b.schlick);if(b.war)q.war=1;if(b.k=='kaserne'&&Array.isArray(b.q)){q.q=b.q.map(Number).filter(e=>UNIT[e]).slice(0,40);q.qp=num(b.qp)}if(b.k=='posten')q.hold=waren(b.hold);if(b.k=='neben')Object.assign(q,{name:String(b.name||'Stadtteil').slice(0,24),stu:Math.max(0,Math.min(3,num(b.stu)|0)),fok:Object.hasOwn(FOK,b.fok)?b.fok:null});n.b.push(q);if(q.i>=n.nid)n.nid=q.i+1}
  for(const s of o.ships||[]){const q={i:num(s.i),m:s.m=='route'?'route':'idle',is:Math.max(-1,Math.min(isl.length-1,num(s.is,-1)|0)),cargo:{},d:0,...(s.kr?{kr:1}:{})},c=waren(s.cargo);for(const g in c)n.stock[g]+=c[g];if(q.is<0)q.m='idle';n.ships.push(q)}
  if(!n.b.some(b=>b.k=='zentrum'))throw 0;if(V<7)for(const o of n.roads)if(T0[o]==2)T0[o]=0;for(const b of n.b)for(let j=0;j<B[b.k].n;j++)for(let i=0;i<B[b.k].n;i++){const o=id(b.x+i,b.y+j);if(T0[o]==2)T0[o]=0}if(V>=6)for(const l of(o.gleis||[]).slice(0,60)){const p=(l.p||[]).map(Number).map(q=>id(q%A+sh,(q/A|0)+sh));if(p.length>4&&p.every((q,i)=>Number.isInteger(q)&&q>=0&&q<N*N&&(!i||D4.some(([a,b])=>p[i-1]+a+b*N==q))))n.gleis.push({i:num(l.i)||n.nid++,a:num(l.a),b:num(l.b),p})}if(V>=7)n.fluss=(o.fluss||[]).slice(0,60).map(f=>f.map(q=>[num(q[0])+sh,num(q[1])+sh,Math.min(5,num(q[2],1))])).filter(f=>f.length>2);if(V<8)n.fluss=flussAlt(n);if(V<9)n.isl=[...n.isl,...anbauen(T0,n.berge,n.fluss,seed)];n.deich=n.deich.filter(o=>!ZU(T0[o]));for(let e=1;e<5;e++)if(num(o.arm?.[e])>0)n.arm[e]=Math.min(999,num(o.arm[e])|0);if(o.pir)n.pir={n:Math.max(0,num(o.pir.n,18)),next:num(o.pir.next,n.t+300),aus:+!!o.pir.aus,ruhe:0};else n.pir={n:18+14*n.era,next:n.t+300,aus:0,ruhe:0};RAID=ZUG=null;PM=null;SEA=null;S=n;refresh();piratInit();second();return S}
