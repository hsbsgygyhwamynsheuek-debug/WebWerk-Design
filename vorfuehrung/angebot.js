/* Baut angebot.pdf (fuer den Betrieb) und telefonzettel.pdf (fuer Richard).
   Aufruf: node vorfuehrung/angebot.js <Ausgabeordner> ["<Firma>" <Kuerzel>]
   Mit Kuerzel wird vorschau-<Kuerzel>.jpg und bild-<Kuerzel>.png aus dem Ordner genommen (siehe entwurf.js).
   Der Firmenname kommt nur in die PDF, nie ins Repo. */
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const aus=path.resolve(process.argv[2]||'.'),firma=process.argv[3]||'',n0=process.argv[4]||'',U='https://claude.ai/artifact/KZSJQu5y4ry5sBZJWS49HS';
const e=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/'/g,'’');
const P='file://'+path.join(__dirname,'autopflege')+'/';
const css=`@font-face{font-family:Archivo;src:url(${P}archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:11.5pt/1.5 Archivo;color:#10151f}
h1,h2{font-weight:800;font-stretch:112%;line-height:1.1;letter-spacing:-.02em;margin:0}p{margin:0}a{color:inherit;text-decoration:none}img{display:block}`;
const angebot=`<style>${css}
.s{width:210mm;height:297mm;padding:14mm 16mm 12mm;display:flex;flex-direction:column;justify-content:space-between}
h1{font-size:25pt}.k p{margin-top:3mm;max-width:150mm}
.web{display:block;background:#07090c;border-radius:5mm;overflow:hidden;position:relative;height:84mm}
.web img{position:absolute;right:-4mm;top:1mm;height:84mm}
.web div{position:absolute;left:8mm;top:0;bottom:0;width:56mm;display:flex;flex-direction:column;justify-content:center;gap:5mm;color:#fff;font-weight:800;font-stretch:112%;font-size:17pt;line-height:1.12}
.kn{background:#ffd326;color:#10151f;border-radius:99mm;padding:2.6mm 6mm;font:700 11.5pt Archivo;align-self:flex-start}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm}.g a{display:block}.g .b{height:46mm;border-radius:4mm;overflow:hidden;background:#1450c8;position:relative}
.g .b img{width:100%;height:100%;object-fit:cover}.g b{display:block;margin-top:2mm}.g span{color:#4a5568}
.pr{display:grid;grid-template-columns:1fr 1fr;border-top:.8mm solid #10151f}.pr>div{padding:4mm 6mm 4mm 0}.pr>div+div{padding-left:6mm;border-left:.3mm solid #c9d3e4}
.pr strong{display:block;font-weight:800;font-stretch:112%;font-size:25pt;line-height:1.1}.pr p{color:#4a5568;margin-top:1mm}
.f{background:#1450c8;color:#fff;border-radius:5mm;padding:6mm 8mm;display:flex;justify-content:space-between;align-items:center;gap:8mm}.f b{font-weight:800;font-stretch:112%;font-size:15pt;line-height:1.2;display:block}
.kl{font-size:8.5pt;line-height:1.45;color:#4a5568}</style>
<div class="s"><div class="k"><h1>${firma?e(firma)+', neu im Netz':'So könnte Ihre Website aussehen'}</h1>
<p>Ich bin Richard, 14, aus Jena, und baue Websites für Betriebe aus der Gegend. ${n0?'Das ist mein Entwurf für Sie, er steht nicht im Netz. Was sich bewegt, sehen Sie auf meiner Musterseite: einfach auf die Bilder tippen.':'Für eine erfundene Autopflege habe ich gezeigt, was geht. Tippen Sie auf die Bilder.'}</p></div>
${n0?`<a class="web" href="${U}"><img src="file://${aus}/vorschau-${n0}.jpg" style="left:0;top:0;right:auto;width:100%;height:auto"><span class="kn" style="position:absolute;right:6mm;bottom:6mm">Wasch-Effekt ansehen</span></a>`:`<a class="web" href="${U}"><img src="${P}sauber.webp"><div>Beim Scrollen wird das Auto gewaschen<span class="kn">Website öffnen</span></div></a>`}
<div class="g"><a href="${U}#clip"><div class="b" style="background:#07090c"><img src="${n0?`file://${aus}/bild-${n0}.png`:P+"clip.webp"}" style="object-position:50% 45%"></div><b>Werbeclip ansehen</b><span>10 Sekunden, hochkant</span></a>
<a href="${U}#beweis"><div class="b"><img src="${P}felge.webp"></div><b>Vorher und nachher</b><span>Mit Ihren eigenen Fotos</span></a>
<a href="${U}#otto"><div class="b"><img src="${P}otter.webp" style="object-position:50% 0"></div><b>Maskottchen</b><span>Eigene Figur für Ihren Betrieb</span></a></div>
<div class="pr"><div><strong>250 €</strong><b>Website</b><p>Fertig in einer Woche, mit Impressum und Datenschutz. Änderungen im ersten Monat kostenlos.</p></div>
<div><strong>380 €</strong><b>Website, Werbeclip und Maskottchen</b><p>Alles zusammen, ein Preis. Der Clip gehört Ihnen und passt für Instagram und WhatsApp.</p></div></div>
<div class="f"><b>Passt Ihnen diese Woche ein kurzes Gespräch?</b><div><a href="tel:+4915172678183"><b>0151 72678183</b></a><a href="mailto:richardbaumgart65@gmail.com">richardbaumgart65@gmail.com</a></div></div>
<p class="kl">Einmalige Preise. Domain und Hosting zahlen Sie selbst, ungefähr 15 € im Jahr. Bezahlt wird erst, wenn Ihnen die Seite gefällt. Ich bin minderjährig, deshalb unterschreiben meine Eltern mit. Alle Bilder und der Clip sind mit künstlicher Intelligenz erzeugt, ${n0?'der Betrieb auf der Musterseite ist erfunden.':'der gezeigte Betrieb ist erfunden.'} Richard Baumgart, Illmitzer Dorfstraße 9, 07751 Jena.</p></div>`;
const zettel=`<style>${css}
.s{width:210mm;height:297mm;padding:15mm 17mm;display:flex;flex-direction:column;justify-content:space-between}
h1{font-size:25pt}h2{font-size:14pt;letter-spacing:0;margin-bottom:2mm}q{quotes:"„" "“"}
.sag{background:#e9eef7;border-radius:4mm;padding:5mm 6mm;font-size:12.5pt}.sag q+q,.sag q{display:block}.sag q+q{margin-top:2.5mm}
dl{margin:0;display:grid;grid-template-columns:52mm 1fr;gap:2.4mm 5mm}dt{font-weight:700}dd{margin:0}
ol{margin:0;padding-left:5mm}li{margin-bottom:1.2mm}.m{border:.4mm solid #7d8aa3;border-radius:4mm;padding:4mm 6mm}.m p+p{margin-top:2mm}</style>
<div class="s"><h1>Dein Telefonzettel</h1>
<div><h2>Vorher</h2><ol><li>Deine Eltern sind mit Anrufen und Preisen einverstanden.</li><li>Der Betrieb hat noch nie Nein gesagt. Dann rufst du nicht noch einmal an.</li><li>Der Betrieb hat keine oder eine alte Website. Ruf vormittags an.</li></ol></div>
<div><h2>Das sagst du</h2><div class="sag"><q>Guten Tag, mein Name ist Richard Baumgart, ich bin 14 und aus Jena. Ich baue Websites für Betriebe aus der Gegend.</q>
<q>Ich habe eine Musterseite für eine Autopflege gebaut. Beim Scrollen wird das Auto eingeschäumt und sauber gewaschen.</q><q>Darf ich Ihnen den Link per E-Mail schicken? Ansehen kostet nichts.</q></div></div>
<div><h2>Wenn sie fragen</h2><dl><dt>Was kostet das?</dt><dd><q>Die Website 250 Euro, einmalig. Mit Werbeclip und Maskottchen 380. Bezahlt wird erst, wenn sie Ihnen gefällt.</q></dd>
<dt>Du bist 14?</dt><dd><q>Ja. Meine Eltern wissen Bescheid und unterschreiben mit.</q></dd>
<dt>Wir haben schon eine Seite.</dt><dd><q>Gut. Darf ich Ihnen trotzdem zeigen, was heute geht?</q></dd>
<dt>Haben Sie so etwas schon gemacht?</dt><dd><q>Ja, für Betriebe aus Jena. Ein Beispiel schicke ich gern mit.</q></dd>
<dt>Nein, danke.</dt><dd><q>Alles klar, danke für Ihre Zeit. Schönen Tag noch.</q> Dann schreibst du mir den Namen, und ich sperre die Nummer.</dd></dl></div>
<div><h2>Nach einem Ja</h2><p>Schreib dir Datum, Name und E-Mail-Adresse auf. Dann geht diese Mail mit dem Angebot raus:</p>
<div class="m" style="margin-top:3mm"><p><b>Betreff: Die Musterseite von eben</b></p><p>Guten Tag Frau/Herr …,</p><p>danke für das nette Gespräch. Wie besprochen kommt hier das Angebot, eine Seite zum Durchtippen. Am besten öffnen Sie zuerst die Website und scrollen langsam nach unten.</p>
<p>Wenn Sie mögen, baue ich einen Entwurf mit Ihren Fotos und Preisen. Passt Ihnen ein kurzer Anruf am Donnerstag?</p><p>Viele Grüße<br>Richard Baumgart, 0151 72678183</p></div></div></div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage();
for(const [n,h] of n0?[['angebot-'+n0,angebot]]:[['angebot',angebot],['telefonzettel',zettel]]){const t=path.join(__dirname,'.tmp'+n+'.html');fs.writeFileSync(t,'<!doctype html><html lang="de"><meta charset="utf-8"><title>'+(n!=='telefonzettel'?'Angebot WebWerk Design':'Telefonzettel')+'</title>'+h);
 await p.goto('file://'+t);await p.waitForTimeout(400);const o=await p.evaluate(()=>{const s=document.querySelector('.s');return s.scrollHeight-s.clientHeight});if(o>0)console.log(n,'laeuft ueber',o);
 await p.pdf({path:path.join(aus,n+'.pdf'),preferCSSPageSize:true,printBackground:true,tagged:true});fs.unlinkSync(t)}await b.close()})();
