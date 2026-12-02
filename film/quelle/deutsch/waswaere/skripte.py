# -*- coding: utf-8 -*-
"""20 "Was waere, wenn"-Skripte (Folgen #2-#21) nach den 5 Viral-Regeln.
Fakten vorsichtig formuliert ("etwa", "oft", "Forscher schaetzen"), wo die Zahl nicht exakt ist.
Erzeugt je Folge eine JSON fuer baue_regel.py."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
def s(text, typ, h, **x): d = dict(text=text, typ=typ, h=h); d.update(x); return d
def nr(n): return dict(typ='zahl', gross=str(n))
V = {}
V['02-internet'] = ["internet","stunden","bargeld","navi","nachrichten","krasseste","kommentare", [
 s("Was wäre, wenn das Internet vierundzwanzig Stunden lang komplett ausfällt?", "handy", "INTERNET AUS?", gross="0", t1="VERBINDUNG", m="ruhig"),
 s("Drei Dinge würden sofort passieren. Und das dritte ist das krasseste.", "punkt", "3 DINGE", pill="AM ENDE"),
 s("Erstens: Kartenzahlung würde an vielen Kassen nicht mehr gehen. Nur noch Bargeld.", "zahl", "1. NUR BARGELD", gross="€"),
 s("Zweitens: Kein Navi, keine Nachrichten, kein Streaming.", "kreis", "2. ALLES STILL", t1="OFFLINE", eng=True),
 s("Drittens: Firmen, Banken und Logistik würden fast stillstehen. Ein Tag würde Milliarden kosten.", "akku", "3. STILLSTAND", von=100, bis=5, m="peak"),
 s("Und das Krasseste: Viele würden merken, wie oft sie eigentlich aufs Handy schauen.", "spiegel", "DU OHNE HANDY?"),
 s("Was würdest du an diesem Tag machen? Schreib es in die Kommentare.", "zahl", "DEIN TAG OFFLINE?", gross="?", m="end")]]
V['03-nie-nacht'] = ["nacht","schlaf","melatonin","pflanzen","tiere","heißer","kommentare", [
 s("Was wäre, wenn es nie wieder Nacht wird?", "allein", "NIE WIEDER NACHT?", m="ruhig"),
 s("Klingt erst mal cool. Aber Punkt drei würde alles verändern.", "punkt", "PUNKT 3", pill="AM ENDE"),
 s("Erstens: Dein Körper bildet das Schlafhormon Melatonin vor allem im Dunkeln. Schlaf würde viel schwerer.", "uhr", "1. KEIN SCHLAF", liste=["22 UHR","2 UHR","5 UHR"]),
 s("Zweitens: Viele Tiere jagen, wandern oder blühen im Tag-Nacht-Rhythmus. Der wäre weg.", "gruppe", "2. TIERE VERWIRRT", modus="zaehlen"),
 s("Drittens: Ohne kühle Nächte würde es auf der Erde immer heißer.", "zahl", "3. HITZE", gross="+°C", m="peak"),
 s("Die Nacht ist also keine verschwendete Zeit. Sie hält uns am Leben.", "ende", "DIE NACHT SCHÜTZT DICH"),
 s("Bist du eher Tag- oder Nachtmensch? Schreib es in die Kommentare.", "zweiwege", "TAG ODER NACHT?", t1="NACHT", t2="TAG", m="end")]]
V['04-strom'] = ["strom","stunden","ampeln","kühlschrank","handynetz","notstrom","kommentare", [
 s("Was wäre, wenn deine Stadt vierundzwanzig Stunden keinen Strom hätte?", "zahl", "24 STUNDEN OHNE STROM?", gross="0 V", m="ruhig"),
 s("Nach ein paar Stunden wird es richtig ernst. Warum, zeig ich dir am Ende.", "punkt", "NACH STUNDEN", pill="AM ENDE"),
 s("Erstens: Ampeln fallen aus. Der Verkehr wird zum Chaos.", "zweiwege", "1. AMPELN AUS", t1="ROT?", t2="GRÜN?"),
 s("Zweitens: Ein geschlossener Kühlschrank hält Essen nur etwa vier Stunden sicher kalt.", "uhr", "2. KÜHLSCHRANK", liste=["1 STD","2 STD","4 STD"]),
 s("Drittens, und das ist das Ernste: Viele Handymasten haben nur für einige Stunden Notstrom. Dann ist auch das Handynetz weg.", "handy", "3. KEIN NETZ", gross="0", t1="BALKEN", m="peak"),
 s("Deshalb raten Behörden, ein paar Tage Vorrat an Wasser und Essen zu haben.", "berg", "VORRAT ANLEGEN"),
 s("Was würdest du als Erstes tun? Schreib es in die Kommentare.", "zahl", "DEIN PLAN?", gross="?", m="end")]]
V['05-bienen'] = ["bienen","drei","viertel","obst","gemüse","schokolade","kommentare", [
 s("Was wäre, wenn alle Bienen verschwinden?", "zahl", "KEINE BIENEN?", gross="0", m="ruhig"),
 s("Was danach auf deinem Teller fehlen würde, wird dich überraschen. Dazu am Ende.", "punkt", "DEIN TELLER", pill="AM ENDE"),
 s("Rund drei Viertel der wichtigsten Nutzpflanzen profitieren von Bestäubern wie Bienen.", "zahl", "BESTÄUBUNG", gross="0", von=0, bis=75, nach="%"),
 s("Erstens: Äpfel, Kirschen und viele Beeren würden viel seltener und teurer.", "graph", "1. OBST WIRD KNAPP", zeige="treppe", t2="PREIS", x1="HEUTE", x2="SPÄTER"),
 s("Zweitens: Auch Gemüse wie Gurken und Kürbisse brauchen Bestäuber.", "gruppe", "2. GEMÜSE", modus="zaehlen"),
 s("Und drittens: Sogar Kakao wird von Insekten bestäubt. Schokolade würde zum Luxus.", "zahl", "3. SCHOKOLADE", gross="€€€", m="peak"),
 s("Getreide wie Weizen würde bleiben, das bestäubt der Wind. Aber der Speiseplan wäre traurig.", "kreis", "NUR NOCH BROT?", t1="WEIZEN"),
 s("Worauf könntest du am wenigsten verzichten? Schreib es in die Kommentare.", "zahl", "DEIN FAVORIT?", gross="?", m="end")]]
V['06-nicht-schlafen'] = ["schlaf","elf","tage","sekundenschlaf","rekord","kommentare","halluzinationen", [
 s("Was wäre, wenn du eine Woche lang nicht schläfst?", "uhr", "7 TAGE WACH?", liste=["TAG 1","TAG 3","TAG 7"], m="ruhig"),
 s("Ein Schüler hat das wirklich gemacht. Wie lange er durchhielt, am Ende.", "punkt", "DER REKORD", pill="AM ENDE"),
 s("Erstens: Schon nach einer Nacht ohne Schlaf lässt deine Konzentration deutlich nach.", "akku", "1. KONZENTRATION", von=100, bis=40),
 s("Zweitens: Dein Gehirn holt sich Sekundenschlaf. Du schläfst kurz ein, ohne es zu merken.", "allein", "2. SEKUNDENSCHLAF"),
 s("Drittens: Nach mehreren Tagen kommen oft Halluzinationen und Gedächtnislücken.", "spiegel", "3. HALLUZINATIONEN", m="peak"),
 s("Der Schüler Randy Gardner blieb neunzehnhundertvierundsechzig elf Tage wach. Bitte nicht nachmachen.", "zahl", "11 TAGE WACH", gross="0", von=0, bis=11, nach=" TAGE"),
 s("Wie viele Stunden schläfst du? Schreib es in die Kommentare.", "zahl", "DEINE STUNDEN?", gross="?", m="end")]]
V['07-erde-steht'] = ["erde","dreht","tausend","kilometer","stunde","halbes","kommentare", [
 s("Was wäre, wenn die Erde plötzlich aufhört, sich zu drehen?", "zahl", "ERDE STOPPT?", gross="0", m="ruhig"),
 s("Das Gefährlichste wäre nicht die Dunkelheit. Was es wirklich ist, gleich.", "punkt", "DAS GEFÄHRLICHSTE", pill="GLEICH"),
 s("Am Äquator dreht sich die Erde mit etwa sechzehnhundert Kilometern pro Stunde.", "zahl", "SO SCHNELL DREHT SIE", gross="0", von=0, bis=1670, nach=" KM/H"),
 s("Erstens: Die Luft würde einfach weiterströmen. Stürme, stärker als jeder Hurrikan.", "graph", "1. MEGA-STÜRME", zeige="welle", t1="WIND", x1="0", x2="1670 KM/H", m="peak"),
 s("Zweitens: Ein Tag würde ein ganzes Jahr dauern. Ein halbes Jahr hell, ein halbes Jahr dunkel.", "uhr", "2. EIN TAG = 1 JAHR", liste=["HELL","HELL","DUNKEL"]),
 s("Drittens: Die Meere würden sich zu den Polen verschieben.", "ringe", "3. MEERE WANDERN", liste=["ÄQUATOR","LAND","MEER","POL"]),
 s("Zum Glück passiert das nicht. Was soll ich als Nächstes stoppen? Schreib es in die Kommentare.", "zahl", "WAS ALS NÄCHSTES?", gross="?", m="end")]]
V['08-alle-springen'] = ["acht","milliarden","springen","nichts","kommentare","erde", [
 s("Was wäre, wenn alle acht Milliarden Menschen gleichzeitig springen?", "gruppe", "ALLE SPRINGEN?", modus="zaehlen", m="ruhig"),
 s("Viele denken, die Erde würde wackeln. Die Antwort ist überraschend.", "punkt", "DIE ANTWORT", pill="GLEICH"),
 s("Alle Menschen zusammen wiegen ungefähr vierhundert Millionen Tonnen.", "zahl", "ALLE MENSCHEN", gross="400 MIO T"),
 s("Klingt viel. Aber die Erde ist rund zehn Billionen Mal schwerer.", "zahl", "DIE ERDE", gross="×10 BIO"),
 s("Das Ergebnis: Die Erde würde sich weniger bewegen als die Breite eines Atoms.", "punkt", "PRAKTISCH NICHTS", m="peak"),
 s("Das Gefährlichste wäre am Ende der Stau, wenn alle wieder nach Hause wollen.", "zweiwege", "DER STAU", t1="CHAOS", t2="HEIM"),
 s("Was wäre deine nächste Frage? Schreib es in die Kommentare.", "zahl", "DEINE FRAGE?", gross="?", m="end")]]
V['09-sonne-weg'] = ["sonne","acht","minuten","kalt","kommentare","weiter", [
 s("Was wäre, wenn die Sonne plötzlich verschwindet?", "zahl", "SONNE WEG?", gross="☀", m="ruhig"),
 s("Das Unheimliche: Du würdest es erst später merken. Wie viel später, gleich.", "punkt", "WANN MERKST DU ES?", pill="GLEICH"),
 s("Licht braucht etwa acht Minuten und zwanzig Sekunden von der Sonne zu uns.", "uhr", "8 MIN 20 SEK", liste=["0 MIN","4 MIN","8 MIN"]),
 s("Erstens: Acht Minuten lang wäre alles normal. Dann wird es dunkel.", "allein", "1. DUNKEL"),
 s("Zweitens: Die Erde würde aus ihrer Bahn geradeaus ins All fliegen.", "zweiwege", "2. RAUS AUS DER BAHN", t1="BAHN", t2="GERADEAUS", m="peak"),
 s("Drittens: Ohne Sonne würde es auf der Erde in wenigen Wochen eisig kalt.", "graph", "3. EISZEIT", zeige="treppe", t2="KÄLTE", x1="TAG 1", x2="WOCHE 4"),
 s("Gut, dass sie noch Milliarden Jahre scheint. Welches Szenario als Nächstes? Schreib es in die Kommentare.", "zahl", "DEIN SZENARIO?", gross="?", m="end")]]
V['10-nichts-trinken'] = ["trinken","drei","tage","wasser","prozent","kommentare", [
 s("Was wäre, wenn du drei Tage lang nichts trinkst?", "uhr", "3 TAGE OHNE WASSER?", liste=["TAG 1","TAG 2","TAG 3"], m="ruhig"),
 s("Schon an Tag eins passiert etwas, das du unterschätzt. Dazu gleich.", "punkt", "TAG 1", pill="GLEICH"),
 s("Dein Körper besteht zu etwa sechzig Prozent aus Wasser.", "zahl", "DEIN KÖRPER", gross="0", von=0, bis=60, nach="%"),
 s("Erstens: Schon bei wenig Wassermangel bekommst du Kopfschmerzen und kannst dich schlechter konzentrieren.", "akku", "1. KOPF LEER", von=100, bis=60),
 s("Zweitens: Dein Herz muss schneller schlagen, weil dein Blut dicker wird.", "graph", "2. HERZ RAST", zeige="welle", t1="PULS", x1="TAG 1", x2="TAG 2"),
 s("Drittens: Nach etwa drei Tagen wird es lebensgefährlich.", "zahl", "3. LEBENSGEFAHR", gross="3 TAGE", m="peak"),
 s("Also: Trink genug. Wie viele Gläser schaffst du am Tag? Schreib es in die Kommentare.", "zahl", "DEINE GLÄSER?", gross="?", m="end")]]
V['11-handy-verbot'] = ["handy","woche","konzentration","schlaf","zeit","kommentare", [
 s("Was wäre, wenn Handys eine Woche lang verboten wären?", "handy", "1 WOCHE OHNE HANDY?", gross="0", t1="APPS", m="ruhig"),
 s("Das dritte Ergebnis würde dich wirklich überraschen.", "punkt", "PUNKT 3", pill="AM ENDE"),
 s("Erstens: Studien zeigen, dass schon ein Handy in Sichtweite die Konzentration verschlechtern kann.", "akku", "1. KONZENTRATION", von=40, bis=100),
 s("Zweitens: Ohne Bildschirm am Abend schlafen viele schneller ein.", "uhr", "2. BESSERER SCHLAF", liste=["22 UHR","23 UHR","SCHLAF"]),
 s("Drittens: Du hättest plötzlich Stunden mehr Zeit. Jeden einzelnen Tag.", "zahl", "3. MEHR ZEIT", gross="0", von=0, bis=4, nach=" STD", m="peak"),
 s("Was würdest du mit dieser Zeit anfangen?", "tuer", "DEINE ZEIT"),
 s("Schreib es in die Kommentare.", "zahl", "SAG ES MIR", gross="?", m="end")]]
V['12-golfstrom'] = ["golfstrom","europa","kälter","winter","kommentare","forscher", [
 s("Was wäre, wenn der Golfstrom stoppt?", "graph", "GOLFSTROM STOPPT?", zeige="welle", t1="STRÖMUNG", x1="JETZT", x2="?", m="ruhig"),
 s("Für Deutschland hätte das eine Folge, an die kaum jemand denkt. Dazu am Ende.", "punkt", "DEUTSCHLAND", pill="AM ENDE"),
 s("Die Meeresströmung bringt warmes Wasser aus der Karibik bis nach Europa.", "zweiwege", "WARMES WASSER", t1="KARIBIK", t2="EUROPA"),
 s("Erstens: Europa würde deutlich kälter werden, vor allem im Winter.", "zahl", "1. KÄLTER", gross="−°C"),
 s("Zweitens: Wetter und Regen würden sich weltweit verschieben.", "ringe", "2. WETTER KIPPT", liste=["HEUTE","STURM","DÜRRE","NEU"]),
 s("Und drittens, für Deutschland: Landwirtschaft und Ernten müssten sich komplett umstellen.", "berg", "3. ERNTEN", m="peak"),
 s("Forscher beobachten, dass die Strömung schwächer wird. Wie siehst du das? Schreib es in die Kommentare.", "zahl", "DEINE MEINUNG?", gross="?", m="end")]]
V['13-fast-food'] = ["monat","fast","food","kilo","kommentare","energie", [
 s("Was wäre, wenn du einen Monat lang nur Fast Food isst?", "kalender", "30 TAGE FAST FOOD?", m="ruhig"),
 s("Ein Mann hat das wirklich gemacht. Sein Ergebnis kommt am Ende.", "punkt", "DAS EXPERIMENT", pill="AM ENDE"),
 s("Erstens: Du würdest dich oft müde und schlapp fühlen.", "akku", "1. MÜDE", von=100, bis=20),
 s("Zweitens: Deine Stimmung schwankt stärker, weil der Zucker hoch und runter geht.", "graph", "2. ACHTERBAHN", zeige="welle", t1="ZUCKER", x1="TAG 1", x2="TAG 30"),
 s("Drittens: Für den Film Super Size Me nahm Morgan Spurlock so in einem Monat rund elf Kilo zu.", "zahl", "3. ERGEBNIS", gross="0", von=0, bis=11, nach=" KG", m="peak"),
 s("Ab und zu ist okay. Jeden Tag eher nicht.", "zweiwege", "AB UND ZU", t1="JEDEN TAG", t2="AB UND ZU"),
 s("Was ist dein Lieblingsessen? Schreib es in die Kommentare.", "zahl", "DEIN FAVORIT?", gross="?", m="end")]]
V['14-10-seiten'] = ["zehn","seiten","bücher","jahr","kommentare", [
 s("Was wäre, wenn du jeden Tag nur zehn Seiten liest?", "zahl", "10 SEITEN AM TAG?", gross="10", m="ruhig"),
 s("Klingt nach nichts. Aber nach einem Jahr kommt eine Zahl raus, die dich schockt.", "punkt", "NACH 1 JAHR", pill="AM ENDE"),
 s("Zehn Seiten dauern ungefähr fünfzehn Minuten.", "uhr", "15 MINUTEN", liste=["5 MIN","10 MIN","15 MIN"]),
 s("Zehn Seiten mal dreihundertfünfundsechzig Tage sind dreitausendsechshundertfünfzig Seiten.", "zahl", "IN EINEM JAHR", gross="0", von=0, bis=3650, nach=" S."),
 s("Das sind ungefähr zwölf Bücher. Mehr als die meisten in mehreren Jahren lesen.", "zahl", "BÜCHER PRO JAHR", gross="0", von=0, bis=12, nach=" BÜCHER", m="peak"),
 s("Kleine Schritte, jeden Tag, schlagen große Pläne.", "graph", "KLEINE SCHRITTE", zeige="treppe", t2="DU", x1="TAG 1", x2="TAG 365"),
 s("Welches Buch würdest du zuerst lesen? Schreib es in die Kommentare.", "zahl", "DEIN BUCH?", gross="?", m="end")]]
V['15-1-euro'] = ["euro","sparen","zinsen","tausend","kommentare", [
 s("Was wäre, wenn du ab sechzehn jeden Tag einen Euro sparst?", "zahl", "1 € AM TAG?", gross="1 €", m="ruhig"),
 s("Das Ergebnis mit Zinsen ist fast unglaublich. Ich zeig es dir am Ende.", "punkt", "MIT ZINSEN", pill="AM ENDE"),
 s("Ein Euro am Tag sind dreihundertfünfundsechzig Euro im Jahr.", "zahl", "PRO JAHR", gross="0", von=0, bis=365, nach=" €"),
 s("Bis zur Rente mit siebenundsechzig sind das ohne Zinsen rund achtzehntausend Euro.", "zahl", "OHNE ZINSEN", gross="0", von=0, bis=18615, nach=" €"),
 s("Bei fünf Prozent Zinsen im Jahr wären es aber rund achtzigtausend Euro.", "zahl", "MIT 5 % ZINSEN", gross="0", von=0, bis=80000, nach=" €", m="peak"),
 s("Das ist die Macht vom Zinseszins: Am Anfang passiert wenig, am Ende sehr viel.", "graph", "ZINSESZINS", zeige="treppe", t2="DEIN GELD", x1="16", x2="67"),
 s("Rechenbeispiel, keine Anlageberatung. Ab wann sparst du? Schreib es in die Kommentare.", "zahl", "AB WANN?", gross="?", m="end")]]
V['16-schwerkraft'] = ["schwerkraft","doppelt","herz","flugzeuge","kommentare", [
 s("Was wäre, wenn sich die Schwerkraft plötzlich verdoppelt?", "zahl", "SCHWERKRAFT × 2?", gross="×2", m="ruhig"),
 s("Punkt drei würde unsere ganze Welt verändern.", "punkt", "PUNKT 3", pill="AM ENDE"),
 s("Erstens: Du würdest dich doppelt so schwer fühlen. Jede Treppe wäre wie ein Berg.", "berg", "1. DOPPELT SCHWER"),
 s("Zweitens: Dein Herz müsste viel härter arbeiten, um das Blut bis in den Kopf zu pumpen.", "akku", "2. HERZ AM LIMIT", von=100, bis=15),
 s("Drittens: Viele Flugzeuge kämen kaum noch vom Boden weg, und alte Brücken könnten einstürzen.", "zweiwege", "3. NICHTS FLIEGT", t1="ABSTURZ", t2="BODEN", m="peak"),
 s("Gut, dass die Schwerkraft genau so ist, wie sie ist.", "ende", "GENAU RICHTIG"),
 s("Was soll ich als Nächstes verdoppeln? Schreib es in die Kommentare.", "zahl", "WAS × 2?", gross="?", m="end")]]
V['17-kein-regen'] = ["regen","jahr","wasser","ernte","kommentare", [
 s("Was wäre, wenn es in Deutschland ein Jahr lang nicht regnet?", "zahl", "1 JAHR KEIN REGEN?", gross="0 MM", m="ruhig"),
 s("Das Schlimmste wäre nicht die Hitze. Was es ist, gleich.", "punkt", "DAS SCHLIMMSTE", pill="GLEICH"),
 s("Erstens: Flüsse würden so niedrig, dass Schiffe nicht mehr fahren können.", "graph", "1. FLÜSSE LEER", zeige="treppe", t2="PEGEL", x1="JAN", x2="DEZ"),
 s("Zweitens: Wälder würden austrocknen. Die Gefahr von Waldbränden steigt stark.", "allein", "2. WALDBRAND"),
 s("Drittens, das Schlimmste: Ernten würden ausfallen und Essen teurer werden.", "zahl", "3. ERNTE", gross="€€€", m="peak"),
 s("Jeder Tropfen Regen ist also wichtiger, als wir denken.", "ende", "REGEN IST WERTVOLL"),
 s("Magst du Regen oder hasst du ihn? Schreib es in die Kommentare.", "zweiwege", "REGEN?", t1="HASSE", t2="MAG", m="end")]]
V['18-zeitreise'] = ["zeitreise","zurück","fehler","heute","kommentare", [
 s("Was wäre, wenn du einen Tag in die Vergangenheit reisen könntest?", "uhr", "1 TAG ZURÜCK?", liste=["HEUTE","GESTERN","?"], m="ruhig"),
 s("Die meisten würden etwas ändern. Aber hier ist der Haken. Dazu am Ende.", "punkt", "DER HAKEN", pill="AM ENDE"),
 s("Erstens: Du würdest vielleicht einen Fehler rückgängig machen.", "spiegel", "1. FEHLER WEG"),
 s("Zweitens: Du würdest dich trauen, etwas zu sagen, das du verschwiegen hast.", "gruppe", "2. DEN MUT", modus="du"),
 s("Und drittens, der Haken: Genau das kannst du auch heute noch tun.", "tuer", "3. HEUTE", m="peak"),
 s("Du brauchst keine Zeitmaschine. Du brauchst nur den ersten Schritt.", "ende", "DER ERSTE SCHRITT"),
 s("Was würdest du ändern? Schreib es in die Kommentare.", "zahl", "WAS ÄNDERN?", gross="?", m="end")]]
V['19-alle-gleich-gross'] = ["menschen","platz","stadt","kommentare","quadratmeter", [
 s("Was wäre, wenn alle Menschen der Welt an einem Ort stehen müssten?", "gruppe", "ALLE AN EINEM ORT?", modus="zaehlen", m="ruhig"),
 s("Wie wenig Platz wir brauchen, glaubst du nicht. Die Antwort gleich.", "punkt", "WIE VIEL PLATZ?", pill="GLEICH"),
 s("Es gibt ungefähr acht Milliarden Menschen.", "zahl", "MENSCHEN", gross="8 MRD"),
 s("Wenn jeder einen halben Quadratmeter Platz hat, brauchen alle zusammen viertausend Quadratkilometer.", "zahl", "PLATZBEDARF", gross="0", von=0, bis=4000, nach=" KM²"),
 s("Das ist ein Quadrat von etwa dreiundsechzig mal dreiundsechzig Kilometern. Ungefähr so groß wie ein kleiner Landkreis.", "kreis", "63 × 63 KM", t1="ALLE MENSCHEN", m="peak"),
 s("Die Welt ist riesig. Und wir sind kleiner, als wir denken.", "ende", "WIR SIND KLEIN"),
 s("Hättest du das gedacht? Schreib es in die Kommentare.", "zahl", "GEDACHT?", gross="?", m="end")]]
V['20-ein-jahr-sport'] = ["jahr","zwanzig","minuten","stunden","kommentare", [
 s("Was wäre, wenn du ein Jahr lang jeden Tag zwanzig Minuten Sport machst?", "zahl", "20 MIN JEDEN TAG?", gross="20", m="ruhig"),
 s("Die Zahl am Ende zeigt, warum Kleinigkeiten so stark sind.", "punkt", "DIE ZAHL", pill="AM ENDE"),
 s("Erstens: Schon nach einigen Wochen fühlen sich die meisten fitter und wacher.", "akku", "1. MEHR ENERGIE", von=30, bis=100),
 s("Zweitens: Bewegung hilft vielen Menschen gegen Stress.", "graph", "2. WENIGER STRESS", zeige="welle", t1="STRESS", x1="WOCHE 1", x2="WOCHE 52"),
 s("Drittens: Zwanzig Minuten mal dreihundertfünfundsechzig Tage sind über hunderteinundzwanzig Stunden.", "zahl", "3. IN EINEM JAHR", gross="0", von=0, bis=121, nach=" STD", m="peak"),
 s("Das sind mehr als fünf volle Tage Training, nur aus zwanzig Minuten.", "graph", "KLEIN, ABER STARK", zeige="treppe", t2="DU", x1="TAG 1", x2="TAG 365"),
 s("Welchen Sport würdest du machen? Schreib es in die Kommentare.", "zahl", "DEIN SPORT?", gross="?", m="end")]]
V['21-kein-zucker'] = ["zucker","monat","energie","schlaf","kommentare", [
 s("Was wäre, wenn du einen Monat lang keinen zugesetzten Zucker isst?", "kreis", "1 MONAT OHNE ZUCKER?", t1="ZUCKER", eng=True, m="ruhig"),
 s("Die ersten Tage sind hart. Was danach passiert, gleich.", "punkt", "DANACH", pill="GLEICH"),
 s("Erstens: Viele haben in den ersten Tagen Heißhunger auf Süßes.", "akku", "1. HEISSHUNGER", von=100, bis=30),
 s("Zweitens: Danach berichten viele von gleichmäßigerer Energie über den Tag.", "graph", "2. STABILE ENERGIE", zeige="treppe", t2="ENERGIE", x1="WOCHE 1", x2="WOCHE 4"),
 s("Drittens: Wenn du Süßes wieder probierst, schmeckt es oft viel süßer als vorher.", "zahl", "3. SÜSSER ALS GEDACHT", gross="!", m="peak"),
 s("Du musst nicht für immer verzichten. Aber ein Monat zeigt dir viel.", "ende", "EIN MONAT REICHT"),
 s("Könntest du das? Schreib es in die Kommentare.", "zweiwege", "SCHAFFST DU ES?", t1="NEIN", t2="JA", m="end")]]
for i, (name, v) in enumerate(V.items(), start=2):
    *pink, saetze = v
    for x in saetze:
        if x['typ'] == 'kalender': x.update(typ='zahl', gross='30 TAGE')
    d = {"tag": f"WAS WÄRE, WENN #{i}", "akzent": "#ffd23f", "tagfarbe": "#000", "cta": "Folg für mehr „Was wäre, wenn“",
         "tonart": ["dunkel", "moll", "heroisch", "hell"][i % 4], "bpm": 88 + (i % 5) * 2, "pink": pink, "saetze": saetze}
    json.dump(d, open(os.path.join(H, name + '.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Skripte geschrieben')
