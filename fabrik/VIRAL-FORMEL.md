# Die Formel der viralen KI-Videos (aus Richards Vorbildern, Dez. 2026)

Ausgewertet: Papa-Drama (75 s), Märchen-Comedy (4:17 min, 10,6 Mio.), Brot-Menschen-Krimi
(8 min, 8,3 Mio.), Masken-Ehefrau mit Ball-Köpfen (90 s), Was-wäre-wenn-Erklärserie (55 s).

1. **Look:** 3D-Animationsfilm, warmes Kinolicht, große ausdrucksstarke Augen.
2. **Ein Bild, das man beim Scrollen nicht kennt:** Köpfe aus Brot, Bällen, Obst – oder eine
   Maske, eine Fee. Die ersten 2 Sekunden müssen „Was ist DAS?“ auslösen.
3. **Ungerechtigkeit:** Eine gute Figur wird ausgelacht, ausgenutzt oder unterschätzt
   (arm, „hässlich“, überarbeitet). Ein arroganter Gegner (Chef, Reicher, verwöhnte Schwester).
4. **Harte, kurze Sätze:** Beleidigungen und freche Konter. Kein Satz länger als ~10 Wörter.
5. **Wendung:** Das Geheimnis kommt raus (sie ist die Schönste, er ist der Besitzer, das Kind
   holt die Polizei) – Gerechtigkeit. Die Zuschauer wollen den Moment erleben.
6. **Cliffhanger:** Schnitt genau vor der Auflösung („Wissen Sie was?“) → „Teil 2“. Bringt
   Follower und Kommentare („Teil 2 bitte!“).
7. **Schnitt:** alle 2–3 s ein neues Bild, 60–90 s pro Teil.
8. **Ein Wort groß in der Mitte**, synchron zur Stimme (fabrik/wortuntertitel.py).
9. **Deutsche Stimmen**, Hinweis „KI-generiert“.

Grenzen: eigene Geschichten und Figuren, nichts 1:1 übernehmen, keine echten Personen und
Marken, keine Nazi-Anspielungen, kein Spott über echte Merkmale von Menschen (Hautfarbe,
Behinderung). Hässlichkeit nur als Märchen-Element (Maske, Fluch), nicht als Witz über Menschen.

## Nachtrag: Chaos-Figur und Titel (Brokkoli-Skelett-Video, 98 s)
10. **Eine feste Hauptfigur als Marke:** Der Account lebt von EINER wiedererkennbaren, absurden
    Figur (Brokkoli-Skelett), die in jedem Video etwas Neues, Verrücktes anstellt. Zuschauer
    folgen der Figur, nicht einer einzelnen Geschichte.
11. **Chaos-Tempo:** alle 1–2 s eine neue absurde Aktion (Idee → Erfolg → Absturz → nächste
    Idee), kaum Dialog, kurze Ausrufe. Funktioniert ohne Sprache, also weltweit.
12. **Titel (Beschreibung) ist der zweite Haken:** neugierig machen, nicht verraten.
    Muster aus den Vorbildern: „Teil 1: …“, „Extra lange Gesamtausgabe Teile 1–6“,
    „Er lachte über … bis er erfuhr, wer …“, eine Frage an die Zuschauer, 1–2 Emojis,
    3–5 Hashtags (#fyp #fürdich #kianimation #geschichte + Thema).
13. **Immer „KI-generierte Inhalte“ einschalten.** Die Vorbilder tun es alle; TikTok verlangt die
    Kennzeichnung realistischer KI-Inhalte und kann ungekennzeichnete Videos entfernen.

## Analyse 19.12.2026: Warum bisher nichts viral ging
1. **KORRIGIERT 19.12.2026: Das Alter ist NICHT der Grund.** Richards Analyse zeigt 98,8 %
   der Aufrufe aus „Für dich“. Das Konto wird also empfohlen. Die Vermutung unten war falsch,
   weil ich eine Annahme als Tatsache dargestellt habe. Der echte Grund steht im Abschnitt
   „Zuschauerbindung“.
   ~~Hauptgrund – Alter:~~ TikTok zeigt Videos von Konten unter 16 grundsätzlich nicht auf der
   Für-dich-Seite (TikTok-Transparenzseite „Protecting teens“, Newsroom 10/2025). Dann sehen
   die Videos fast nur Follower. Kein Video-Trick ändert das. Alter fälschen: NEIN (Verstoß
   gegen die Nutzungsbedingungen, Konto kann gesperrt werden). Legal: mit den Eltern reden.
2. **Mehrere Videos gleichzeitig gepostet** (15.12.: drei Videos innerhalb von 2 Minuten um
   20:27). Sie nehmen sich gegenseitig die Zuschauer weg. Immer mindestens 2 Stunden Abstand.
3. **Teil 2 ohne Teil 1 ist für Fremde wertlos.** Serien helfen erst, wenn Teil 1 schon läuft.
   Bis dahin: lieber kurze, in sich abgeschlossene Videos (7–15 s, Frage am Ende).
4. **Langsamer Anfang:** z. B. Pizza Teil 2 beginnt mit 1,5 s dunklem Fenster. Die erste
   halbe Sekunde muss schon die Figur oder den Konflikt zeigen.
5. **Die Videos sahen billig aus:** Standbilder mit Zoom, keine Mimik, kein Mund, Computerstimme.
   Virale KI-Serien 2026 sind echt animiert. Richard hat es selbst gesagt: „sehen scheiße aus“.

## Gelernt aus Dominik Lebersorger, „KI Videos haben die Singularität erreicht“ (YouTube 3MLlA3ItqOo)
Ganzes Transkript gelesen (9:20 min). Gesponsert von Higgsfield (Werbung, Ultra + Rabattcode).
- **Muse Video 2 (Meta, auf Higgsfield):** realistischster Handy-Look, 4–30 s, Ton und Sprache
  eingebaut, Referenzbilder möglich, **1 Credit pro Sekunde** (7x günstiger als das vorherige
  Spitzenmodell).
- **Arbeitsweise:** Wunsch einfach formulieren, Claude schreibt die Higgsfield-Prompts,
  ein Prüfer kontrolliert das Ergebnis. Aufgaben auf mehrere Schritte verteilen.
- **KI-Dramaserien als Kurzvideos** machen laut ihm Zahlen wie echte Serien.
- **Nicht übernehmen:** Personen austauschen (Deepfake), Ultra-Plan (Werbung, zu groß).

## Rezept Muse-Video (getestet 19.12.2026, 970-muse-schnitzel.mp4, 10 Credits)
Ergebnis: Figuren aus der Serie wiedererkennbar, echte Mimik, Lippen, deutsche Sätze, Pointe.
1. Szenenbild der Serie als `image_references` hochladen (Figuren bleiben gleich).
2. Modell `muse_video_2_0`, 10 s, 9:16.
3. Prompt auf Englisch, in **4 Shots mit Sekunden** gegliedert:
   Shot 1 (0–2 s) sofort der Konflikt in Nahaufnahme, Shot 2 Reaktion der 970 mit Satz,
   Shot 3 Gegenreaktion mit Satz, Shot 4 stumme Pointe.
4. Deutsche Sätze wörtlich in Anführungszeichen, höchstens 2 kurze Sätze, Stimme beschreiben
   („deep, calm, threatening“). Dazu: „Only these German lines are spoken, clearly lip-synced.
   No on-screen text, no subtitles, no logos.“
5. Danach: auf 1080x1920 hochskalieren, `fabrik/wortuntertitel.py` mit Korrektur
   (Whisper hört „meins“ als „Mainz“), Bilder und „Erkannt:“-Zeile prüfen.
6. Vorher immer Kosten schätzen und Richard fragen. Kaufentscheidungen treffen die Eltern.

## Zuschauerbindung (aus Richards TikTok-Analyse, 19.12.2026)
Ein 30-s-Video: 98,8 % „Für dich“. Die Kurve fällt in den **ersten 2 s von 100 % auf etwa 40 %**
und endet bei etwa 10 %. Das heißt: TikTok zeigt das Video Fremden, die meisten wischen in den
ersten 2 Sekunden weg. Danach testet TikTok das Video nicht weiter.
Regeln daraus:
1. **Die erste Sekunde entscheidet.** Sofort Bewegung, Gesicht und Konflikt. Kein Vorspann,
   kein dunkles Bild, kein langsamer Zoom.
2. **Kurz:** 8–12 s statt 30 s. Wer bis zum Ende schaut, zählt doppelt (Wiederholung).
3. **Echte Animation** (Muse Video 2) statt Standbild. Die Bilder müssen sich bewegen.
4. Nach jedem Video prüfen: Anteil nach 2 s, durchschnittliche Wiedergabezeit,
   „Vollständig angesehen“.

## Analysen 14.–17.12.2026 (8 Teil-Videos, je 30 s)

- 230–700 Aufrufe, 98 % ueber Fuer dich. Die Reichweite ist also da.
- Durchschnittlich nur 4–8 s geschaut, 13–27 % der Laenge, 2–6 % bis zum Ende.
- Die meisten springen bei 0:01–0:02 ab. Bei 0:02 sind nur noch ~40 % da.
- Teil 2 laeuft am schlechtesten (Chili Teil 2: 4,0 s, 2,2 % bis Ende). Wer
  Teil 1 nicht kennt, wischt weg. Das „Teil 2"-Schild oben verstaerkt das.
- Bestes Video: Mist-Horst Teil 1 (8,0 s, 27 %). Es startet mit einer Szene
  mit zwei Figuren und Konflikt, nicht mit einer Einzelfigur vor leerem Hintergrund.

Folgen:
1. Keine 30-s-Videos und keine Teil-2-Videos mehr. Ein Video = eine Pointe, 8–12 s.
2. Keine „Teil 1/2"-Schilder ins Bild.
3. Die erste Sekunde zeigt schon den Konflikt (zwei Figuren, etwas passiert).
4. Pizza Teil 1+2 aus dem Plan genommen und durch kurze Videos ersetzt.

## Gelernt aus FLOT – „I Made This Viral AI Video in Minutes (Higgsfield + Claude Tutorial)" (19.12.2026)

Ablauf aus dem Video:
1. **Stil festlegen:** 2–3 Beispielvideos im Wunschstil zeigen, Stil beschreiben
   und fuer alle weiteren Schritte festhalten.
2. **Geschichte zerlegen:** Story in Szenen teilen, alle Figuren auflisten.
3. **Figuren zuerst als Bild:** Fuer jede Figur ein Bild erzeugen (Nano Banana,
   ca. 2 Credits pro Bild), bestes aussuchen. Die anderen Figuren mit dem ersten
   Bild als Vorlage im gleichen Stil erzeugen. So sehen alle gleich aus.
4. **Freigegebene Bilder sind die Vorlage** fuer jedes Video. Im Video-Prompt
   wird jede Figur per Tag ihrem Bild zugeordnet.
5. **Video pro Szene:** 9:16, 720p reicht, spaeter hochskalieren.
   Kosten im Video (15 s): Kling 4.0 Flash ~30 Credits, Seedance 2.0 ~68,
   Seedance 2.5 ~133 (beste Qualitaet).
6. **Ton:** Geraeusche kommen vom Videomodell. Stimmen extra oder mit einem
   Modell, das Sprache gleich mitmacht.
7. Mehrere Modelle mit demselben Prompt testen, das beste behalten.

Was wir daraus machen:
- Feste Figurenbilder fuer 970, 67, Peppo einmal erzeugen und fuer jedes Video
  wiederverwenden (gleicher Look in jedem Video = wiedererkennbare Serie).
- Hauptmodell bleibt Muse Video 2 (10 s ~10 Credits, deutsche Stimmen gleich dabei).
  Fuer Szenen ohne Sprache Kling Flash als guenstige Alternative testen.
- Bei 1000 Credits im Monat: ca. 60 Muse-Videos, Seedance 2.5 nur fuer Ausnahmen.

## Gelernt aus MarcIt – „Die 4 faulsten Wege in 2027 mit KI Videos Geld zu verdienen (Muse 2)" (19.12.2026)

- Muse 2 ist in der Higgsfield-Arena weit oben und das guenstigste Topmodell:
  ein 30-s-Clip kostet unter 1 Euro. Haelt Figuren ueber Szenen gleich und
  laesst sie natuerlich sprechen.
- Ablauf: 1) Video einer gerade gut laufenden Seite als Vorlage nehmen,
  2) sekundengenau zerlegen lassen (was passiert wann, Look, Stimme, warum
  Leute dranbleiben), 3) daraus einen EIGENEN Prompt bauen – Prinzip uebernehmen,
  nicht kopieren, 4) in Muse 2 erzeugen.
- Feste Figur: erst ein Referenzbild, dann jedes Video damit.
- Wichtigster Tipp: relatable sein und **direkt mit etwas Provokantem starten**.
  Passt zu unseren Zahlen (Absprung in Sekunde 1).
- Faceless-Seiten mit einem klaren Thema wachsen schnell (eine Seite: 9 Videos,
  100.000 Follower). Gefahr: alle sehen gleich aus – eigene Note noetig.
- KI-Serien: feste Figuren, Geschichte mit Spannung bis zur entscheidenden Stelle.
  ABER: unsere Zahlen zeigen, dass Teil 2 schlecht laeuft. Fuer uns: jede Folge
  muss allein funktionieren, Serie nur ueber wiederkehrende Figuren.
- Geld verdienen (Guides, bezahlte Folgen, Kooperationen) ist fuer Richard
  (14) jetzt kein Thema – das braeuchte die Eltern und ein Gewerbe.

## Merkzettel aus allen 3 Videos (nochmal komplett gelesen, 19.12.2026)

Quellen: Dominik Lebersorger (Muse-Vorstellung), FLOT (Higgsfield+Claude-Tutorial),
MarcIt (4 Wege mit Muse 2). Gelesen wurden die vollstaendigen Untertitel. Was nur
im Bild zu sehen war (Prompts in der Videobeschreibung, Einblendungen), fehlt.

Gemeinsam in allen dreien:
1. **Muse Video 2** ist das Modell der Wahl: realistischster Look, Ton + Sprache
   eingebaut, Figuren bleiben ueber Szenen gleich, 1 Credit/Sekunde, bis 30 s.
2. **Claude schreibt die Prompts**, man selbst beschreibt nur einfach, was man will.
3. **Referenzen zuerst**: erst feste Figurenbilder (Referenzbild/Charakterbogen),
   dann jedes Video damit. Stil einmal festlegen, nie wechseln.
4. **Pruefen**: ein zweiter Durchgang kontrolliert jedes Ergebnis (Dominik:
   „Pruefer-Agent“). Bei uns: Bilder ansehen + Whisper-Check + Untertitel.
5. **Vorbild nehmen, nicht kopieren**: virales Video sekundengenau zerlegen
   (was passiert wann, Look, Stimme, warum man dranbleibt) und daraus Eigenes machen.
6. **Start provokant und relatable** (MarcIt). Bei uns ohnehin Pflicht wegen Absprung in s 1.
7. Mehrere Modelle testen ist erlaubt (Kling Flash guenstig, Seedance 2.5 teuer/beste
   Qualitaet), Muse bleibt Standard.

Bewusst NICHT uebernehmen:
- Personen austauschen oder echte Menschen nachbauen (Deepfake).
- Ultra-Plan und Jahresabo (Werbung in den Videos, fuer uns zu gross).
- Geld verdienen ueber bezahlte Folgen/Guides – Richard ist 14, das braeuchte Eltern + Gewerbe.

Rabattcode aus Dominik- und MarcIt-Video: HIGGSGIFT_75 (laut MarcIt 75 %, galt
beim Kauf am 19.12. nicht fuer Plus Monatlich – dort automatisch 20 % „rich_personal_promo“).
