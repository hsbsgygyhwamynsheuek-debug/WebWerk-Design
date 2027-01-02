# -*- coding: utf-8 -*-
"""Was waere, wenn #22-#41. Gleiche Regeln wie skripte.py; Zahlen gerundet und vorsichtig formuliert."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
def s(text, typ, h, **x): d = dict(text=text, typ=typ, h=h); d.update(x); return d
Q = lambda h, **x: s(h[0], 'zahl', h[1], gross='?', m='end', **x)
V = {}
V['22-nur-wasser'] = ["zucker","kilo","wasser","monat","kommentare", [
 s("Was wäre, wenn du einen Monat lang nur Wasser statt Softdrinks trinkst?", "zweiwege", "NUR WASSER?", t1="COLA", t2="WASSER", m="ruhig"),
 s("Die Zahl am Ende wird dich schocken.", "punkt", "DIE ZAHL", pill="AM ENDE"),
 s("Eine Dose Cola hat ungefähr fünfunddreißig Gramm Zucker.", "zahl", "1 DOSE", gross="0", von=0, bis=35, nach=" G"),
 s("Erstens: Viele merken schon nach ein paar Tagen, dass der Heißhunger auf Süßes weniger wird.", "akku", "1. WENIGER HEISSHUNGER", von=20, bis=90),
 s("Zweitens: Dein Körper bekommt keine Zuckerspitzen mehr, und deine Energie wird gleichmäßiger.", "graph", "2. STABILE ENERGIE", zeige="treppe", t2="ENERGIE", x1="TAG 1", x2="TAG 30"),
 s("Drittens: Wer sonst jeden Tag eine Dose trinkt, spart in einem Monat rund ein Kilo Zucker.", "zahl", "3. IN 30 TAGEN", gross="0", von=0, bis=1050, nach=" G", m="peak"),
 *[Q(("Was ist dein Lieblingsgetränk? Schreib es in die Kommentare.", "DEIN GETRÄNK?"))]]]
V['23-10000-schritte'] = ["schritte","japan","kilometer","kommentare", [
 s("Was wäre, wenn du jeden Tag zehntausend Schritte gehst?", "zahl", "10.000 SCHRITTE?", gross="10.000", m="ruhig"),
 s("Woher die Zahl eigentlich kommt, wird dich überraschen. Dazu am Ende.", "punkt", "DIE HERKUNFT", pill="AM ENDE"),
 s("Zehntausend Schritte sind ungefähr sieben bis acht Kilometer.", "zahl", "SO WEIT", gross="≈ 7,5 KM"),
 s("Erstens: Bewegung hilft deinem Herz und deiner Laune.", "akku", "1. MEHR ENERGIE", von=30, bis=100),
 s("Zweitens: Studien zeigen, dass schon sechs- bis achttausend Schritte viel bringen.", "graph", "2. AUCH WENIGER HILFT", zeige="treppe", t2="NUTZEN", x1="0", x2="10.000"),
 s("Drittens, die Herkunft: Die Zahl stammt aus einer japanischen Werbung für Schrittzähler von neunzehnhundertfünfundsechzig.", "zahl", "3. WERBUNG 1965", gross="1965", m="peak"),
 Q(("Wie viele Schritte machst du am Tag? Schreib es in die Kommentare.", "DEINE SCHRITTE?"))]]
V['24-everest'] = ["everest","zugspitze","sauerstoff","kommentare", [
 s("Was wäre, wenn der Mount Everest in Deutschland stehen würde?", "berg", "EVEREST IN DEUTSCHLAND?", m="ruhig"),
 s("Punkt drei würde dein Leben gefährden.", "punkt", "PUNKT 3", pill="AM ENDE"),
 s("Der Everest ist achttausendachthundertneunundvierzig Meter hoch.", "zahl", "EVEREST", gross="0", von=0, bis=8849, nach=" M"),
 s("Erstens: Er wäre rund dreimal so hoch wie die Zugspitze, unser höchster Berg.", "zahl", "1. 3× ZUGSPITZE", gross="×3"),
 s("Zweitens: Man könnte ihn bei klarem Wetter aus sehr großer Entfernung sehen.", "allein", "2. ÜBERALL SICHTBAR"),
 s("Drittens: Am Gipfel gibt es nur etwa ein Drittel so viel Sauerstoff pro Atemzug wie bei uns unten.", "akku", "3. KAUM LUFT", von=100, bis=33, m="peak"),
 Q(("Würdest du hochklettern? Schreib es in die Kommentare.", "WÜRDEST DU?"))]]
V['25-ein-prozent'] = ["prozent","besser","siebenunddreißig","kommentare", [
 s("Was wäre, wenn du jeden Tag nur ein Prozent besser wirst?", "zahl", "1 % BESSER?", gross="1 %", m="ruhig"),
 s("Nach einem Jahr kommt eine Zahl raus, die fast keiner glaubt.", "punkt", "NACH 1 JAHR", pill="AM ENDE"),
 s("Ein Prozent klingt nach nichts. Ein bisschen mehr lernen, ein bisschen mehr trainieren.", "zahl", "KLEIN", gross="1 %"),
 s("Aber eins Komma null eins hoch dreihundertfünfundsechzig sind siebenunddreißig Komma acht.", "zahl", "NACH 1 JAHR", gross="37,8×", m="peak"),
 s("Andersrum: Jeden Tag ein Prozent schlechter, und nach einem Jahr bleibt fast nichts übrig.", "zahl", "1 % SCHLECHTER", gross="0,03×"),
 s("Kleine Schritte entscheiden also alles.", "graph", "KLEINE SCHRITTE", zeige="treppe", t2="DU", x1="TAG 1", x2="TAG 365"),
 Q(("Worin willst du ein Prozent besser werden? Schreib es in die Kommentare.", "DEIN 1 %?"))]]
V['26-mond-springen'] = ["mond","sechsmal","höher","kilo","kommentare", [
 s("Was wäre, wenn du auf dem Mond springst?", "zahl", "SPRUNG AUF DEM MOND?", gross="🌕", m="ruhig"),
 s("Wie hoch du kommst, glaubst du nicht. Die Antwort gleich.", "punkt", "WIE HOCH?", pill="GLEICH"),
 s("Auf dem Mond ist die Schwerkraft nur etwa ein Sechstel so stark wie auf der Erde.", "zahl", "SCHWERKRAFT", gross="1/6"),
 s("Erstens: Wer hier sechzig Kilo wiegt, fühlt sich dort wie zehn Kilo.", "zahl", "1. LEICHT", gross="0", von=60, bis=10, nach=" KG"),
 s("Zweitens: Du könntest ungefähr sechsmal so hoch springen.", "berg", "2. SECHSMAL HÖHER", m="peak"),
 s("Drittens: Ohne Luft gibt es keinen Wind. Deine Fußspuren bleiben dort sehr lange erhalten.", "allein", "3. SPUREN BLEIBEN"),
 Q(("Würdest du zum Mond fliegen? Schreib es in die Kommentare.", "WÜRDEST DU?"))]]
V['27-mars'] = ["mars","minus","kohlendioxid","blau","kommentare", [
 s("Was wäre, wenn du plötzlich auf dem Mars stehst?", "allein", "AUF DEM MARS?", m="ruhig"),
 s("Der Sonnenuntergang dort ist das Verrückteste. Dazu am Ende.", "punkt", "DER SONNENUNTERGANG", pill="AM ENDE"),
 s("Erstens: Die Luft besteht zu etwa fünfundneunzig Prozent aus Kohlendioxid. Atmen unmöglich.", "zahl", "1. KEINE ATEMLUFT", gross="0", von=0, bis=95, nach=" % CO₂"),
 s("Zweitens: Im Durchschnitt ist es dort etwa minus sechzig Grad kalt.", "zahl", "2. EISKALT", gross="−60 °C"),
 s("Drittens: Du wärst viel leichter. Die Schwerkraft ist nur etwa achtunddreißig Prozent der Erde.", "zahl", "3. LEICHTER", gross="38 %"),
 s("Und das Verrückteste: Auf dem Mars ist der Sonnenuntergang blau.", "zahl", "BLAUER SONNENUNTERGANG", gross="🔵", m="peak"),
 Q(("Würdest du zum Mars fliegen? Schreib es in die Kommentare.", "MARS ODER NICHT?"))]]
V['28-loch-erde'] = ["loch","minuten","grad","kern","kommentare", [
 s("Was wäre, wenn du durch ein Loch quer durch die Erde springst?", "zahl", "QUER DURCH DIE ERDE?", gross="↓", m="ruhig"),
 s("Wie lange du fällst, ist die verrückteste Zahl. Gleich.", "punkt", "WIE LANGE?", pill="GLEICH"),
 s("Erstens: Im Erdkern ist es mehrere tausend Grad heiß, ähnlich heiß wie die Oberfläche der Sonne.", "zahl", "1. KERN", gross="≈ 5.000 °C"),
 s("Zweitens: Ohne Luftwiderstand würdest du immer schneller fallen, bis zur Mitte.", "graph", "2. IMMER SCHNELLER", zeige="treppe", t2="TEMPO", x1="START", x2="MITTE"),
 s("Drittens: Nach etwa zweiundvierzig Minuten kämst du auf der anderen Seite an.", "uhr", "3. 42 MINUTEN", liste=["10 MIN","30 MIN","42 MIN"], m="peak"),
 s("Gedankenexperiment, natürlich. So ein Loch kann niemand bauen.", "zahl", "NUR THEORIE", gross="?"),
 Q(("Wo würdest du rauskommen? Schreib es in die Kommentare.", "WO KOMMST DU RAUS?"))]]
V['29-sprache'] = ["sprache","minuten","stunden","kommentare", [
 s("Was wäre, wenn du jeden Tag fünfzehn Minuten eine neue Sprache lernst?", "zahl", "15 MIN SPRACHE?", gross="15", m="ruhig"),
 s("Nach einem Jahr hast du mehr geschafft, als du denkst. Die Zahl kommt am Ende.", "punkt", "NACH 1 JAHR", pill="AM ENDE"),
 s("Erstens: Nach ein paar Wochen verstehst du die ersten einfachen Sätze.", "akku", "1. ERSTE SÄTZE", von=0, bis=30),
 s("Zweitens: Wer jeden Tag übt, vergisst weniger als jemand, der einmal pro Woche lange lernt.", "zweiwege", "2. JEDEN TAG GEWINNT", t1="1× DIE WOCHE", t2="JEDEN TAG"),
 s("Drittens: Fünfzehn Minuten mal dreihundertfünfundsechzig Tage sind über einundneunzig Stunden.", "zahl", "3. IN EINEM JAHR", gross="0", von=0, bis=91, nach=" STD", m="peak"),
 s("Das ist mehr als so mancher Sprachkurs. Ganz nebenbei.", "graph", "GANZ NEBENBEI", zeige="treppe", t2="DU", x1="TAG 1", x2="TAG 365"),
 Q(("Welche Sprache würdest du lernen? Schreib es in die Kommentare.", "DEINE SPRACHE?"))]]
V['30-antarktis'] = ["antarktis","grad","monate","dunkel","kommentare", [
 s("Was wäre, wenn du ein Jahr in der Antarktis lebst?", "zahl", "1 JAHR ANTARKTIS?", gross="❄", m="ruhig"),
 s("Das Härteste ist nicht die Kälte. Was es ist, am Ende.", "punkt", "DAS HÄRTESTE", pill="AM ENDE"),
 s("Erstens: Dort wurde die kälteste Temperatur der Erde gemessen: minus neunundachtzig Grad.", "zahl", "1. KÄLTEREKORD", gross="−89 °C"),
 s("Zweitens: Es ist eine der trockensten Gegenden der Welt, eine Eiswüste.", "kreis", "2. EISWÜSTE", t1="EIS"),
 s("Drittens, das Härteste: Im Winter geht die Sonne dort monatelang nicht auf.", "uhr", "3. MONATE DUNKEL", liste=["MAI","JUNI","JULI"], m="peak"),
 s("Forscher, die dort überwintern, müssen mental sehr stark sein.", "allein", "MENTAL STARK"),
 Q(("Würdest du es ein Jahr aushalten? Schreib es in die Kommentare.", "HÄLTST DU DURCH?"))]]
V['31-asteroid'] = ["asteroid","dinosaurier","kilometer","millionen","kommentare", [
 s("Was wäre, wenn ein Asteroid wie bei den Dinosauriern die Erde trifft?", "zahl", "ASTEROID?", gross="☄", m="ruhig"),
 s("Am gefährlichsten wäre nicht der Einschlag selbst. Dazu gleich.", "punkt", "DAS GEFÄHRLICHSTE", pill="GLEICH"),
 s("Vor etwa sechsundsechzig Millionen Jahren schlug ein rund zehn Kilometer großer Asteroid ein.", "zahl", "VOR 66 MIO JAHREN", gross="10 KM"),
 s("Erstens: Es gab riesige Flutwellen und Brände.", "graph", "1. FLUTWELLEN", zeige="welle", t1="WELLEN", x1="TAG 1", x2="TAG 2"),
 s("Zweitens, das Gefährlichste: Staub verdunkelte den Himmel, Pflanzen wuchsen kaum noch.", "allein", "2. KEIN LICHT", m="peak"),
 s("Drittens: Die meisten Dinosaurier starben aus. Kleine Säugetiere überlebten.", "gruppe", "3. DIE KLEINEN BLIEBEN", modus="du"),
 Q(("Gute Nachricht: Die NASA beobachtet solche Asteroiden. Welches Szenario als Nächstes? Schreib es in die Kommentare.", "DEIN SZENARIO?"))]]
V['32-tiefsee'] = ["tiefsee","meter","druck","dunkel","kommentare", [
 s("Was wäre, wenn du bis zum tiefsten Punkt des Meeres tauchst?", "zahl", "TIEFSTER PUNKT?", gross="↓", m="ruhig"),
 s("Was dich da unten erwartet, ist kaum vorstellbar. Dazu am Ende.", "punkt", "DA UNTEN", pill="AM ENDE"),
 s("Der Marianengraben ist fast elftausend Meter tief.", "zahl", "MARIANENGRABEN", gross="0", von=0, bis=10900, nach=" M"),
 s("Erstens: Schon ab etwa tausend Metern ist es komplett dunkel.", "allein", "1. STOCKDUNKEL"),
 s("Zweitens: Der Druck ist über tausendmal so hoch wie an der Oberfläche.", "zahl", "2. DRUCK", gross="×1.000", m="peak"),
 s("Drittens: Trotzdem leben dort unten Tiere, die selbst leuchten können.", "zahl", "3. LEUCHTENDE TIERE", gross="✨"),
 Q(("Würdest du in die Tiefsee tauchen? Schreib es in die Kommentare.", "WÜRDEST DU?"))]]
V['33-stunde-lernen'] = ["stunde","lernen","stunden","kommentare", [
 s("Was wäre, wenn du ein Jahr lang jeden Tag eine Stunde etwas Neues lernst?", "zahl", "1 STUNDE AM TAG?", gross="1 STD", m="ruhig"),
 s("Was du am Ende kannst, wird dich überraschen.", "punkt", "AM ENDE", pill="GLEICH"),
 s("Erstens: Eine Stunde mal dreihundertfünfundsechzig Tage sind dreihundertfünfundsechzig Stunden.", "zahl", "1. IN EINEM JAHR", gross="0", von=0, bis=365, nach=" STD"),
 s("Zweitens: Das sind über fünfzehn volle Tage reines Lernen.", "zahl", "2. VOLLE TAGE", gross="15 TAGE"),
 s("Drittens: Damit kannst du die Grundlagen von fast jeder Fähigkeit lernen. Programmieren, Gitarre oder eine Sprache.", "ringe", "3. NEUE FÄHIGKEIT", liste=["START","BASICS","ÜBUNG","KÖNNEN"], raus=True, m="peak"),
 s("Eine Stunde ist weniger als die meisten am Handy scrollen.", "handy", "WENIGER ALS HANDY", gross="1 STD", t1="SCROLLEN"),
 Q(("Was würdest du lernen? Schreib es in die Kommentare.", "WAS LERNST DU?"))]]
V['34-kein-social-media'] = ["social","media","stunden","tage","kommentare", [
 s("Was wäre, wenn du ein Jahr lang kein Social Media benutzt?", "handy", "1 JAHR OHNE SOCIAL MEDIA?", gross="0", t1="APPS", m="ruhig"),
 s("Die Zeit, die du zurückbekommst, ist riesig. Die Zahl kommt am Ende.", "punkt", "DEINE ZEIT", pill="AM ENDE"),
 s("Erstens: Weltweit verbringen Menschen im Schnitt über zwei Stunden pro Tag in sozialen Netzwerken.", "zahl", "1. PRO TAG", gross="2+ STD"),
 s("Zweitens: Viele berichten, dass sie sich ohne ständiges Vergleichen entspannter fühlen.", "akku", "2. WENIGER STRESS", von=30, bis=90),
 s("Drittens: Zwei Stunden am Tag sind über siebenhundert Stunden im Jahr. Das sind rund dreißig ganze Tage.", "zahl", "3. IM JAHR", gross="0", von=0, bis=30, nach=" TAGE", m="peak"),
 s("Was du mit einem ganzen Monat Lebenszeit machen könntest.", "tuer", "1 MONAT LEBENSZEIT"),
 Q(("Wie viele Stunden sind es bei dir? Schreib es in die Kommentare.", "DEINE ZEIT?"))]]
V['35-halber-sauerstoff'] = ["sauerstoff","hälfte","kilometer","kommentare", [
 s("Was wäre, wenn die Luft plötzlich nur noch halb so viel Sauerstoff hätte?", "akku", "HALB SO VIEL LUFT?", von=100, bis=50, m="ruhig"),
 s("Bergsteiger kennen das Gefühl. Was es mit dir macht, gleich.", "punkt", "DAS GEFÜHL", pill="GLEICH"),
 s("Erstens: Das wäre ungefähr so wie in fünfeinhalb Kilometern Höhe.", "berg", "1. WIE AUF 5.500 M"),
 s("Zweitens: Schon Treppensteigen würde dich völlig außer Atem bringen.", "akku", "2. AUSSER ATEM", von=100, bis=20),
 s("Drittens: Viele würden Kopfschmerzen bekommen, und Feuer würde schlechter brennen.", "zahl", "3. KOPFSCHMERZEN", gross="!", m="peak"),
 s("Jeder Atemzug ist also ein kleines Wunder.", "ende", "ATME TIEF"),
 Q(("Wusstest du das? Schreib es in die Kommentare.", "WUSSTEST DU DAS?"))]]
V['36-lichtgeschwindigkeit'] = ["licht","sekunden","minuten","jahre","kommentare", [
 s("Was wäre, wenn du mit Lichtgeschwindigkeit reisen könntest?", "zahl", "SO SCHNELL WIE LICHT?", gross="⚡", m="ruhig"),
 s("Selbst dann wäre eine Reise unfassbar lang. Welche, am Ende.", "punkt", "DIE LÄNGSTE REISE", pill="AM ENDE"),
 s("Licht schafft rund dreihunderttausend Kilometer pro Sekunde.", "zahl", "PRO SEKUNDE", gross="300.000 KM"),
 s("Erstens: Zum Mond bräuchtest du nur etwa eine Sekunde.", "zahl", "1. MOND", gross="≈ 1 S"),
 s("Zweitens: Zur Sonne etwa acht Minuten.", "uhr", "2. SONNE", liste=["2 MIN","5 MIN","8 MIN"]),
 s("Drittens: Bis zum nächsten Stern nach der Sonne bräuchtest du trotzdem über vier Jahre.", "zahl", "3. NÄCHSTER STERN", gross="4,2 JAHRE", m="peak"),
 Q(("Wohin würdest du reisen? Schreib es in die Kommentare.", "DEIN ZIEL?"))]]
V['37-venus'] = ["venus","tag","jahr","grad","kommentare", [
 s("Was wäre, wenn du auf der Venus leben würdest?", "zahl", "LEBEN AUF DER VENUS?", gross="♀", m="ruhig"),
 s("Ein Tag dort ist verrückter als alles, was du kennst. Dazu am Ende.", "punkt", "EIN TAG DORT", pill="AM ENDE"),
 s("Erstens: Es ist dort über vierhundertfünfzig Grad heiß. Heiß genug, um Blei zu schmelzen.", "zahl", "1. GLÜHEND HEISS", gross="460 °C"),
 s("Zweitens: Der Luftdruck ist etwa neunzigmal so hoch wie bei uns.", "zahl", "2. DRUCK", gross="×90"),
 s("Drittens, das Verrückteste: Ein Tag auf der Venus dauert länger als ein Jahr dort.", "uhr", "3. TAG > JAHR", liste=["JAHR","TAG","?"], m="peak"),
 s("Die Venus dreht sich so langsam, dass sie einmal um die Sonne kommt, bevor sie sich einmal ganz gedreht hat.", "graph", "SO LANGSAM", zeige="welle", t1="DREHUNG", x1="TAG 0", x2="TAG 243"),
 Q(("Welcher Planet als Nächstes? Schreib es in die Kommentare.", "WELCHER PLANET?"))]]
V['38-marathon'] = ["marathon","kilometer","kalorien","kommentare", [
 s("Was wäre, wenn du ohne Training einen Marathon läufst?", "zahl", "MARATHON OHNE TRAINING?", gross="42 KM", m="ruhig"),
 s("Bei Kilometer dreißig passiert etwas, das Läufer fürchten. Gleich.", "punkt", "KILOMETER 30", pill="GLEICH"),
 s("Ein Marathon ist zweiundvierzig Komma eins neun fünf Kilometer lang.", "zahl", "DIE STRECKE", gross="42,195 KM"),
 s("Erstens: Du verbrennst dabei grob dreitausend Kalorien.", "zahl", "1. KALORIEN", gross="0", von=0, bis=3000, nach=" KCAL"),
 s("Zweitens, der gefürchtete Moment: Viele gehen um Kilometer dreißig die Energiereserven aus. Läufer nennen das die Wand.", "akku", "2. DIE WAND", von=100, bis=5, m="peak"),
 s("Drittens: Ohne Training drohen Verletzungen. Deshalb trainieren Läufer viele Wochen vorher.", "graph", "3. TRAINING", zeige="treppe", t2="FORM", x1="WOCHE 1", x2="WOCHE 16"),
 Q(("Würdest du einen Marathon laufen? Schreib es in die Kommentare.", "WÜRDEST DU?"))]]
V['39-business-16'] = ["business","sechzehn","eltern","familiengericht","kommentare", [
 s("Was wäre, wenn du mit sechzehn dein eigenes Business startest?", "zahl", "BUSINESS MIT 16?", gross="16", m="ruhig"),
 s("Es gibt eine Regel, die fast keiner kennt. Dazu am Ende.", "punkt", "DIE REGEL", pill="AM ENDE"),
 s("Erstens: Du sammelst Erfahrung, während andere noch überlegen.", "zweiwege", "1. ERFAHRUNG", t1="ÜBERLEGEN", t2="MACHEN"),
 s("Zweitens: Fehler kosten dich jetzt am wenigsten. Du hast Zeit, daraus zu lernen.", "graph", "2. AUS FEHLERN LERNEN", zeige="treppe", t2="DU", x1="16", x2="20"),
 s("Drittens, die Regel: In Deutschland brauchst du dafür unter achtzehn die Zustimmung deiner Eltern und des Familiengerichts.", "zahl", "3. DIE REGEL", gross="§ 112", m="peak"),
 s("Also: Rede mit deinen Eltern und fang klein an.", "tuer", "FANG KLEIN AN"),
 Q(("Was würdest du verkaufen? Schreib es in die Kommentare.", "DEINE IDEE?"))]]
V['40-blitz'] = ["blitz","grad","sekunden","kilometer","kommentare", [
 s("Was wäre, wenn ein Blitz direkt neben dir einschlägt?", "zahl", "BLITZ NEBEN DIR?", gross="⚡", m="ruhig"),
 s("Es gibt einen Trick, mit dem du merkst, wie nah ein Gewitter ist. Dazu am Ende.", "punkt", "DER TRICK", pill="AM ENDE"),
 s("Erstens: Ein Blitz kann rund dreißigtausend Grad heiß werden, heißer als die Oberfläche der Sonne.", "zahl", "1. SO HEISS", gross="30.000 °C"),
 s("Zweitens: Der Donner ist so laut, weil die Luft explosionsartig heiß wird.", "graph", "2. DONNER", zeige="welle", t1="KNALL", x1="0", x2="1 S"),
 s("Drittens, der Trick: Zähl die Sekunden zwischen Blitz und Donner und teile durch drei. Das sind ungefähr die Kilometer.", "uhr", "3. SEKUNDEN ÷ 3", liste=["1","2","3"], m="peak"),
 s("Sobald du Donner hörst, such dir sofort Schutz in einem Gebäude oder Auto.", "allein", "SCHUTZ SUCHEN"),
 Q(("Hast du schon mal einen Blitz ganz nah gesehen? Schreib es in die Kommentare.", "NAH DRAN?"))]]
V['41-frueher-aufstehen'] = ["stunde","früher","tage","kommentare", [
 s("Was wäre, wenn du ein Jahr lang jeden Tag eine Stunde früher aufstehst?", "uhr", "1 STUNDE FRÜHER?", liste=["7 UHR","6:30","6 UHR"], m="ruhig"),
 s("Die Zahl am Ende zeigt, wie viel Zeit du eigentlich hast.", "punkt", "DIE ZAHL", pill="AM ENDE"),
 s("Erstens: Morgens ist es ruhig. Keine Nachrichten, keine Ablenkung.", "allein", "1. RUHE"),
 s("Zweitens: Wichtig ist, dass du dafür auch früher schlafen gehst. Sonst fehlt dir der Schlaf.", "zweiwege", "2. FRÜHER INS BETT", t1="SPÄT", t2="FRÜH"),
 s("Drittens: Eine Stunde mal dreihundertfünfundsechzig sind dreihundertfünfundsechzig Stunden. Über fünfzehn ganze Tage.", "zahl", "3. IN EINEM JAHR", gross="0", von=0, bis=15, nach=" TAGE", m="peak"),
 s("Fünfzehn Tage nur für dich und deine Ziele.", "ende", "ZEIT FÜR DICH"),
 Q(("Was würdest du mit dieser Stunde machen? Schreib es in die Kommentare.", "DEINE STUNDE?"))]]
for name, v in V.items():
    i = int(name[:2]); *pink, saetze = v
    d = {"tag": f"WAS WÄRE, WENN #{i}", "akzent": "#ffd23f", "tagfarbe": "#000", "cta": "Folg für mehr „Was wäre, wenn“",
         "tonart": ["dunkel", "moll", "heroisch", "hell"][i % 4], "bpm": 88 + (i % 5) * 2, "pink": pink, "saetze": saetze}
    json.dump(d, open(os.path.join(H, name + '.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Skripte geschrieben')
