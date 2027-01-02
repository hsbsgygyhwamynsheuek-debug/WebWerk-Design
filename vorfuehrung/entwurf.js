/* Baut aus der Musterseite je Betrieb einen Entwurf als eine einzige HTML-Datei plus Angebot als PDF.
   Aufruf: node vorfuehrung/entwurf.js entwuerfe/autopflege
   Erwartet dort betriebe.json, klein-<n>.mp4 und bild-<n>.png. entwuerfe/ ist nicht im Repo. */
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process'),{chromium}=require('playwright');
const O=path.resolve(process.argv[2]),A=path.join(__dirname,'autopflege');
const typ={webp:'image/webp',woff2:'font/woff2',mp4:'video/mp4',png:'image/png'};
const uri=f=>`data:${typ[path.extname(f).slice(1)]};base64,${fs.readFileSync(f).toString('base64')}`;
const e=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/'/g,'’');
const tausch=(s,a,b)=>{const n=typeof a==='string'?s.split(a).length-1:[...s.matchAll(new RegExp(a.source,'g'))].length;if(n!==1)throw Error('Stelle nicht eindeutig: '+a);return s.replace(a,()=>b)};
(async()=>{const br=await chromium.launch();
await Promise.all(JSON.parse(fs.readFileSync(path.join(O,'betriebe.json'))).map(async b=>{
 let s=fs.readFileSync(path.join(A,'index.html'),'utf8');const F=e(b.firma);
 s=tausch(s,'<title>Blankwerk Autopflege</title>',`<title>Entwurf ${F}</title>`);
 s=tausch(s,/<meta name="claude:search"[^>]*>\n/,'');
 s=tausch(s,/<meta name="description"[^>]*>/,`<meta name="description" content="Entwurf, nicht veröffentlicht.">`);
 s=tausch(s,/<p class="muster">.*?<\/p>/,`<p class="muster">Entwurf von <a href="#impressum">WebWerk Design</a> für ${F}. Nicht veröffentlicht, nicht vom Betrieb.</p>`);
 s=tausch(s,'>Blankwerk</a>',`>${e(b.kurz)}</a>`);
 s=tausch(s,'Handwäsche, bis sich die Lampen im Lack spiegeln','Sauber, bis sich die Lampen im Lack spiegeln');
 s=tausch(s,/<h2>Was kostet mein Auto\?<\/h2>[\s\S]*?<\/fieldset>/,`<h2>Was soll gemacht werden?</h2><p class="klein">${e(b.extra)}</p>`);
 s=tausch(s,'<a href="#preise">Preise</a>','<a href="#preise">Leistungen</a>');
 s=tausch(s,'<a href="#fragen">Fragen</a>','<a href="#fragen">Kontakt</a>');
 s=tausch(s,/<ul class="tafel" id="tafel"><\/ul>/,'<ul class="tafel" id="tafel"></ul><p class="klein" style="margin-top:16px">Die Leistungen stammen aus Ihren öffentlichen Einträgen. Preise setzen wir ein, wenn Sie das möchten.</p>');
 s=tausch(s,'Bremsstaub frisst sich in den Klarlack. Wir lösen ihn an und gehen mit dem Pinsel in jede Ecke.','Beispielbild. Hier stehen später Ihre eigenen Felgen-Fotos.');
 s=tausch(s,'Kaffee, Krümel, Hundehaare. Erst saugen, dann mit Wasser ausspülen und absaugen.','Beispielbild. Ein Foto vorher, eins nachher, das reicht schon.');
 s=tausch(s,'Otto prüft jeden Kofferraum. Er findet auch das Bonbon unter dem Kindersitz.','Otto wäre Ihr Maskottchen, wenn er Ihnen gefällt. Name, Tier und Farben suchen Sie aus.');
 s=tausch(s,/ data-w="1">Innenreinigung anfragen/,'>Termin anfragen');
 s=tausch(s,/<div class="neben"><label>Autogröße[\s\S]*?<\/select><\/label>\s*<label>Wunschtag(.*?)<\/label><\/div>/,'<label>Wunschtag<input type="date" id="tag" required></label>');
 s=tausch(s,/<div id="fragen">[\s\S]*?<\/details>\s*<\/div><\/div>/,`<div id="fragen"><h2>So finden Kunden Sie</h2><div class="fragen" style="padding-top:24px"><h3>${F}</h3><p style="margin-top:8px;font-size:18px">${b.adresse}</p><p style="margin-top:16px"><a href="tel:${b.tel.replace(/\s/g,'').replace(/^0/,'+49')}" style="font-size:20px;font-weight:700;display:inline-block;padding:12px 0">${b.tel}</a></p><p class="klein" style="margin-top:16px">Ihre Öffnungszeiten tragen wir zusammen ein.</p></div></div>`);
 s=tausch(s,/<h2>Musterbetrieb<\/h2>\s*<p>.*?<\/p>/,`<h2>Entwurf</h2><p>Diese Seite ist ein unverbindlicher Vorschlag für ${F}. Sie ist nicht online. Name, Anschrift und Telefon stammen aus öffentlichen Verzeichnissen und werden gelöscht, wenn Sie das möchten.</p>`);
 s=tausch(s,'Beim Aufruf verarbeitet der Hostinganbieter technisch nötige Daten wie die IP-Adresse (Art. 6 Abs. 1 lit. f DSGVO). ','');
 s=tausch(s,'Der Clip gehört zur Musterseite und zeigt, was ich außer der Website noch mache.','Schon mit Ihrem Namen am Ende.');
 s=tausch(s,'</style>','.marke{line-height:1.15}nav{flex:none}@media(max-width:480px){.marke{font-size:17px}}</style>');
 const i=s.indexOf('/* Leistungen:'),j=s.indexOf("const d=new Date()");
 s=s.slice(0,i)+`const L=${JSON.stringify(b.leistungen.map(x=>x.map(e)))};
$('tafel').innerHTML=L.map((l,i)=>\`<li><div><h3>\${l[0]}</h3><p>\${l[1]}</p></div><button class="waehl" data-w="\${i}" aria-label="\${l[0]} auswählen">Auswählen</button></li>\`).join('');
$('leistung').innerHTML=L.map((l,i)=>\`<option value="\${i}">\${l[0]}</option>\`).join('');
document.querySelectorAll('[data-w]').forEach(b=>b.addEventListener('click',()=>{$('leistung').value=b.dataset.w;$('termin').scrollIntoView()}));
`+s.slice(j);
 s=tausch(s,"})}, ${l[3][$('auto').value]} €`;","})}`;");
 s=tausch(s,'Hier wurde nichts verschickt, es ist die Musterseite.','Hier wurde nichts verschickt, es ist ein Entwurf.');
 s=tausch(s,'grid-template-columns:minmax(0,1fr) 130px 170px 140px','grid-template-columns:minmax(0,1fr) 140px');
 s=tausch(s,'.waehl{grid-row:2;grid-column:2}}','}');
 s=tausch(s,/<script type="module">[\s\S]*?<\/script>\n/,'');
 s=s.replace('clip.webp',uri(path.join(O,`bild-${b.n}.png`))).replace('clip.mp4',uri(path.join(O,`klein-${b.n}.mp4`)));
 s=s.replace(/(src="|url\()([a-z]+\.(webp|woff2))/g,(m,p,f)=>p+uri(path.join(A,f)));
 const h=path.join(O,`entwurf-${b.n}.html`);fs.writeFileSync(h,s);
 // Vorschaubild fuers Angebot
 const p=await br.newPage({viewport:{width:1180,height:640},deviceScaleFactor:1.5}),f=[];p.on('pageerror',x=>f.push(x.message));p.on('request',r=>/^https?:/.test(r.url())&&f.push('fremd '+r.url()));
 await p.goto('file://'+h);await p.waitForTimeout(500);
 await p.evaluate(()=>{document.querySelector('.muster').remove();const w=document.getElementById('wasch');scrollTo({top:w.offsetHeight-innerHeight,behavior:'instant'})});await p.waitForTimeout(400);await p.screenshot({path:path.join(O,`vorschau-${b.n}.jpg`),type:'jpeg',quality:88});
 if(f.length)console.log(b.n,'FEHLER',f);await p.close();
 execFileSync('node',[path.join(__dirname,'angebot.js'),O,b.firma,b.n],{stdio:'inherit'});
}));await br.close()})();
