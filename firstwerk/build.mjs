// Erzeugt die fertigen HTML-Dateien aus src/ und den Texten unten. Aufruf: node build.mjs
import {readFileSync,writeFileSync} from 'node:fs';
const zeichen=`<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M2 43H17V6H42V15" fill="none" stroke="currentColor" stroke-width="6"/><path d="M46 43H27V25H38" fill="none" stroke="currentColor" stroke-width="6"/></svg>`;
const seiten={dachsanierung:'Dachsanierung',metalldach:'Metalldach',fassade:'Fassade',neubau:'Neubau'};
const rahmen=(datei,titel,text,inhalt,{klasse='',bild='p1',robots=''}={})=>{
  const h=datei==='index'?'':'index.html';
  const nav=[['dachsanierung.html','Sanierung'],['metalldach.html','Metalldach'],['fassade.html','Fassade'],['neubau.html','Neubau'],[`${h}#projekte`,'Projekte'],[`${h}#betrieb`,'Betrieb']];
  const akt=u=>u===`${datei}.html`?' aria-current="page"':'';
  const vorhaben=seiten[datei]; const termin=datei==='index'?'#termin':`index.html${vorhaben?`?vorhaben=${vorhaben}`:''}#termin`;
  return `<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${titel}</title>
<meta name="description" content="${text}">
<meta name="theme-color" content="${datei==='index'?'#b9cbd4':'#dbe4e6'}">${robots}
<meta property="og:title" content="${titel}"><meta property="og:description" content="${text}"><meta property="og:type" content="website"><meta property="og:locale" content="de_DE"><meta property="og:image" content="assets/img/og.jpg">
<link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/sgx.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/sg.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
<script type="module" src="js/main.js"></script>
</head>
<body class="${klasse}">
<a class="sprung" href="#inhalt">Zum Inhalt springen</a>
<header class="kopf">
  <a class="marke" href="${h||'#haus'}" aria-label="FIRSTWERK, Startseite">${zeichen}<span>FIRSTWERK</span></a>
  <nav aria-label="Hauptmenü"><ul>${nav.map(([u,t])=>`<li><a href="${u}"${akt(u)}>${t}</a></li>`).join('')}</ul></nav>
  <a class="knopf" href="${termin}">Termin vereinbaren</a>
  <button class="menue-auf" type="button" aria-haspopup="dialog">Menü</button>
</header>
<dialog class="menue dunkel" aria-label="Menü"><div class="menue-innen">
  <div class="menue-oben"><span class="marke">${zeichen}<span style="opacity:1">FIRSTWERK</span></span><button class="menue-zu" type="button">Schließen</button></div>
  <ul>${[...nav.slice(0,4),[`${h}#material`,'Material'],...nav.slice(4),[`${h}#fragen`,'Fragen']].map(([u,t])=>`<li><a href="${u}"${akt(u)}>${t}</a></li>`).join('')}</ul>
  <a class="knopf" href="${termin}">Dachbegehung vereinbaren</a>
</div></dialog>
${inhalt}
<footer class="fuss dunkel"><div class="fuss-raster">
  <div><span class="marke">${zeichen}<span style="opacity:1">FIRSTWERK</span></span><p>Dachdecker-Meisterbetrieb für Dächer, Metall und Fassaden.</p></div>
  <div><strong>Leistungen</strong><ul>${nav.slice(0,4).map(([u,t])=>`<li><a href="${u}">${t}</a></li>`).join('')}</ul></div>
  <div><strong>Kontakt</strong><a href="tel:+4930555000">030 555 000</a><br><a href="mailto:dach@firstwerk.example">dach@firstwerk.example</a></div>
  <div><strong>Rechtliches</strong><ul><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li></ul></div>
</div><p class="hinweis">FIRSTWERK ist ein fiktives Unternehmen. Häuser und Dächer auf dieser Website sind am Rechner modelliert, Kontaktdaten sind Platzhalter.</p></footer>
<div class="leiste dunkel weg"><a class="knopf rand" href="tel:+4930555000">Anrufen</a><a class="knopf" href="${termin}">Begehung vereinbaren</a></div>
</body>
</html>
`};
const L={
 dachsanierung:{t:'Ein altes Dach verdient ein zweites Leben.',kf:'#1b252b',kt:'#eef3f4',bild:'neu',alt:'Saniertes Haus mit Schieferdach und zwei Kupfergauben',w:1800,h:1200,
  i:'Wir nehmen Ihr Dach Schicht für Schicht auf, reparieren, was trägt, und bauen darüber ein neues.',
  uh:'Was zur Sanierung gehört',u:[['Zustand klären','Deckung, Lattung, Holz und Anschlüsse. Feuchte Stellen messen wir, bevor wir über Preise reden.'],['Alte Deckung abnehmen','Abschnitt für Abschnitt. Brauchbare Ziegel legen wir auf Wunsch für Nebendächer zurück.'],['Dämmen','Zwischen den Sparren, darüber oder beides. Wie viel sinnvoll ist, rechnen wir für Ihr Haus aus.'],['Neu decken','Schiefer, Ziegel, Biberschwanz oder Metall, mit allen Einfassungen aus unserer Werkstatt.'],['Raum gewinnen','Gauben und Dachfenster planen wir gleich mit. Nachträglich wird es teurer.']],
  dh:'Der Zeitpunkt entscheidet über die Kosten.',d:['Ein paar verrutschte Ziegel kosten wenig. Bleibt das Wasser zwei Winter lang unbemerkt, geht es um Lattung, Dämmung und Balken.','Achten Sie auf dunkle Flecken an der Dachschräge, auf Ziegelsplitter in der Rinne und auf Licht, das durch den Dachboden fällt. Ein Anruf reicht, wir sehen nach.'],db:'alt-detail',da:'Bemooste alte Dachziegel mit Lücken'},
 metalldach:{t:'Blech kann mehr als dicht sein.',kf:'#4a281d',kt:'#fff',bild:'p4',alt:'Pavillon mit grün patiniertem Kupferdach',w:2000,h:1125,
  i:'Stehfalzdächer aus Kupfer, Zink und Aluminium. In der eigenen Werkstatt gekantet, auf dem Dach von Hand geschlossen.',
  uh:'Was wir aus Metall bauen',u:[['Stehfalzdächer','Doppelt gefalzte Bahnen vom First bis zur Traufe, ohne sichtbare Schrauben.'],['Gauben und Kamine','Einfassungen aus einem Stück, wo es die Form erlaubt. Jede Naht weniger ist eine mögliche Leckstelle weniger.'],['Rinnen und Fallrohre','Halbrund, kastenförmig oder verdeckt hinter der Traufe.'],['Vordächer und Abdeckungen','Für Mauern, Attiken und Eingänge, passend zum Hauptdach.']],
  dh:'Warum der Falz hält.',d:['Metall dehnt sich in der Sonne aus. Eine zehn Meter lange Kupferbahn wächst zwischen Winter und Hochsommer um gut einen Zentimeter.','Deshalb wird sie nirgends festgeschraubt. Verdeckte Hafte greifen in den Falz und lassen das Blech gleiten. Das Dach arbeitet, und es bleibt dicht.'],db:'falz',da:'Kupferbahnen mit Stehfalz'},
 fassade:{t:'Eine Wand darf Wetter tragen.',kf:'#dbe4e6',kt:'#131c20',bild:'p1',alt:'Langhaus mit schwarzer Metallfassade und Giebel aus Lärche',w:2000,h:1125,
  i:'Hinterlüftete Fassaden aus Schiefer, Metall und Holz. Vom selben Team, das auch Ihr Dach deckt.',
  uh:'Womit wir Wände bekleiden',u:[['Schiefer','Vom ruhigen Rechteck bis zur Schuppe. Besonders stark, wenn Dach und Wand ineinander übergehen.'],['Metall','Winkelstehfalz, Kassetten oder schmale Paneele in Zink, Kupfer und Aluminium.'],['Holz','Lärche oder Douglasie, senkrecht geschalt. Unbehandelt wird sie mit den Jahren silbergrau.'],['Dämmung dahinter','Zwischen Wand und Bekleidung sitzt die Dämmung, davor ein Luftspalt, der alles trocken hält.']],
  dh:'Die Luft dahinter arbeitet mit.',d:['Zwischen Bekleidung und Dämmung bleiben einige Zentimeter frei. Dort steigt Luft auf und nimmt Feuchtigkeit mit.','Schlagregen erreicht die Wand gar nicht erst. Im Sommer hält der Spalt einen Teil der Hitze vom Mauerwerk fern.'],db:'schieferwand',da:'Schieferfassade mit Kupferfallrohr'},
 neubau:{t:'Das Dach beginnt vor dem ersten Balken.',kf:'#a3d2c0',kt:'#131c20',bild:'p3',alt:'Haus mit Biberschwanzdach und dunkler Holzfassade',w:1500,h:1200,
  i:'Wir setzen uns mit Architekturbüro und Zimmerei an den Tisch, solange Änderungen noch nichts kosten.',
  uh:'Was wir beim Neubau übernehmen',u:[['Details zeichnen','Traufe, Ortgang, Kehle und Anschluss an die Wand, bevor ausgeschrieben wird.'],['Material festlegen','Mit Mustern im Tageslicht und einem Blick auf Gewicht, Neigung und Umgebung.'],['Decken und abdichten','Steil- und Flachdach samt Unterdach, Dämmung und Rinnen.'],['Vorbereiten','Befestigungen für Photovoltaik, Laufroste und Schneefang sitzen von Anfang an richtig.']],
  dh:'Für Architekturbüros',d:['Schicken Sie uns Schnitte und Ansichten, gern auch als Skizze. Wir melden uns mit Hinweisen zu Neigung, Aufbauhöhen und Blechstößen.','Auf Wunsch bauen wir ein Musterstück im Maßstab eins zu eins. Daran lässt sich mehr klären als in drei Besprechungen.'],db:'traufe',da:'Traufe mit Kupferrinne, Stehfalzdach und Holzfassade'}
};
const out=(n,s)=>{writeFileSync(`${n}.html`,s);console.log(n)};
out('index',rahmen('index','FIRSTWERK | Dachdecker-Meisterbetrieb für Dach, Metall und Fassade','FIRSTWERK saniert Dächer, deckt Neubauten und fertigt Metalldächer und Fassaden. Vereinbaren Sie eine Dachbegehung.',readFileSync('src/index.html','utf8'),{klasse:'start'}));
const reihenfolge=Object.keys(L), satz={dachsanierung:'Altes Dach, neu gedacht',metalldach:'Kupfer, Zink, Aluminium',fassade:'Schiefer, Metall, Holz',neubau:'Von der ersten Skizze an'};
for(const k of reihenfolge){const s=L[k];
 out(k,rahmen(k,`${seiten[k]} | FIRSTWERK`,s.i,`<main id="inhalt">
<section class="seite-kopf${s.kt!=='#131c20'?' dunkel':''}" style="--kf:${s.kf};--kt:${s.kt}">
  <div><h1>${s.t}</h1><div class="unter"><p class="gross">${s.i}</p><div><a class="knopf" href="index.html?vorhaben=${seiten[k]}#termin">Begehung vereinbaren</a></div></div></div>
  <div class="bild"><img src="assets/img/${s.bild}.webp" width="${s.w}" height="${s.h}" alt="${s.alt}" fetchpriority="high"></div>
</section>
<section class="block umfang"><h2>${s.uh}</h2><ul>${s.u.map(([a,b])=>`<li><h3>${a}</h3><p>${b}</p></li>`).join('')}</ul></section>
<section class="detail dunkel"><img src="assets/img/${s.db}.webp" width="1300" height="1300" loading="lazy" alt="${s.da}"><div><h2>${s.dh}</h2>${s.d.map(p=>`<p>${p}</p>`).join('')}</div></section>
<section class="block weiter"><h2 class="sr">Weitere Leistungen</h2><ul>${reihenfolge.filter(x=>x!==k).map(x=>`<li><a href="${x}.html"><b>${seiten[x]}</b><span>${satz[x]}</span></a></li>`).join('')}</ul></section>
<section class="block ruf" style="background:var(--patina)"><h2>Zeigen Sie uns Ihr Dach.</h2><a class="knopf" href="index.html?vorhaben=${seiten[k]}#termin">Dachbegehung vereinbaren</a></section>
</main>`,{klasse:s.kt!=='#131c20'?'nacht':''}));}
const recht=(d,t,b)=>out(d,rahmen(d,`${t} | FIRSTWERK`,`${t} von FIRSTWERK, einem fiktiven Unternehmen.`,`<main id="inhalt" class="recht"><h1>${t}</h1>${b}</main>`,{robots:'\n<meta name="robots" content="noindex">'}));
recht('impressum','Impressum','<h2>Hinweis</h2><p>FIRSTWERK ist ein fiktives Unternehmen. Diese Website ist eine Gestaltungsarbeit und bietet keine Leistungen an.</p><h2>Platzhalter für den echten Betrieb</h2><p>Hier stehen vor einer Veröffentlichung: Name und Rechtsform, Anschrift, Vertretung, Telefon und E-Mail, Registereintrag, Umsatzsteuer-ID, zuständige Handwerkskammer, Berufsbezeichnung und Aufsichtsbehörde.</p><h2>Bilder und Schrift</h2><p>Alle Bilder wurden für diese Website in 3D modelliert und gerendert. Schriften: Special Gothic und Special Gothic Expanded One, SIL Open Font License.</p>');
recht('datenschutz','Datenschutz','<h2>Was diese Website speichert</h2><p>Nichts. Es gibt keine Cookies, keine Statistik und keine Inhalte von fremden Servern. Auch die Schriften liegen auf dieser Website.</p><h2>Das Anfrageformular</h2><p>Das Formular zeigt nur, wie eine Anfrage aussehen würde. Ihre Eingaben bleiben im Browser und werden nicht übertragen.</p><h2>Vor einer Veröffentlichung</h2><p>Für einen echten Betrieb gehören hierher der Verantwortliche, der Hosting-Anbieter, die Rechtsgrundlagen der Verarbeitung und die Rechte der Betroffenen.</p>');
out('404',rahmen('404','Seite nicht gefunden | FIRSTWERK','Diese Seite gibt es nicht.','<main id="inhalt" class="recht"><h1>Hier fehlt ein Ziegel.</h1><p style="margin:1.5rem 0 2rem">Diese Seite gibt es nicht oder nicht mehr.</p><a class="knopf" href="index.html">Zur Startseite</a></main>',{robots:'\n<meta name="robots" content="noindex">'}));
