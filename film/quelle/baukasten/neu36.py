import json,copy
T={'mensa':'v07','pov':'v05','klasse':'v04','bank':'v09','gruss':'v08','zahl':'v01','woche':'v03','erz':'v02','nacht':'v10','neu':'v06'}
# (datum, zeit, vorlage, name, [titel], [rede], (gr1, gr2, kl), hashtag)
L=[
("2026-12-22","18:30","mensa","letzter-tag",["Letzter Schultag vor den Ferien:"],["Endlich Ferien.","Er hat gelächelt!"],("Wie viele Tage","noch bis Ferien?","👇"),"ferien"),
("2026-12-22","20:30","pov","abschreiben",["POV: Du schreibst bei der 970 ab."],["Ich seh dich.","Seite zwei ist falsch."],("Hättest du","weitergemacht?","Ehrlich 👇"),"schule"),
("2026-12-23","18:30","zahl","ferientage",["Stopp. So viele Tage Ferien hast du noch."],["Das ist viel zu wenig!"],("Wie viele","hast du noch?","Schreib's 👇"),"ferien"),
("2026-12-23","20:30","klasse","zeugnis",["Wenn die Zeugnisse kommen:","Ihre Zahlen:"],["Ich hab nur Einsen."],("Was steht auf","deinem Zeugnis?","Sei ehrlich 👇"),"zeugnis"),
("2026-12-24","18:30","bank","geschenk",["Die 970 hat noch nie ein Geschenk bekommen.","Bis heute."],["Frohe Weihnachten.","Ist das für mich?"],("Was schenkst du","deinem besten Freund?","👇"),"weihnachten"),
("2026-12-24","20:30","gruss","hallo",["Die 970 kennt deinen Namen.","Du kennst seinen nicht."],["Guten Morgen, Pfirsich."],("Wie heißt","die 970 wirklich?","Rate mal 👇"),"schule"),
("2026-12-25","18:30","erz","geheimnis",["Das Geheimnis der 970:"],["Niemand weiß, warum seine Zahl so hoch ist.","Er war nie einen Tag krank.","Er war nie zu spät.","Und niemand hat ihn je ankommen sehen."],("Was ist sein","Geheimnis?","Theorien 👇"),"geheimnis"),
("2026-12-25","20:30","mensa","pudding",["Wenn es heute Pudding gibt:"],["Ich nehm alle fünf.","Dann eben Brot."],("Was gibt's bei euch","nie genug?","👇"),"mensa"),
("2026-12-26","18:30","neu","neue-kekse",["Der Neue ist zurück.","Die 970 wartet schon."],["Du schon wieder.","Ich hab Kekse mitgebracht."],("Team 970","oder Team Neu?","👇"),"schule"),
("2026-12-26","20:30","pov","handy",["POV: Dein Handy klingelt im Unterricht."],["Geh ruhig ran.","Sag, du rufst zurück."],("Was ist dir","Peinlichstes passiert?","👇"),"schule"),
("2026-12-27","18:30","klasse","spontantest",["Lehrer: Wir schreiben spontan einen Test.","Ihre Zahlen:"],["Ich bin bereit."],("Wer ist bei euch","immer bereit?","Markier ihn 👇"),"test"),
("2026-12-27","20:30","bank","mathe",["Die 970 hat noch nie geholfen.","Bis heute."],["Kannst du Mathe?","Ich kann alles."],("Welches Fach","kannst du gar nicht?","👇"),"mathe"),
("2026-12-28","18:30","nacht","letzte-stunde",["Nach der letzten Stunde:"],["Ist hier noch jemand?","Hallo?","Ich bin immer hier.","Du hast was vergessen."],("Was hat sie","vergessen?","Rate 👇"),"gruselig"),
("2026-12-28","20:30","woche","woche",["Montag","Dienstag","Mittwoch","Donnerstag"],["Warum ist erst Donnerstag?"],("Welcher Tag","ist der schlimmste?","👇"),"schule"),
("2026-12-29","18:30","gruss","lehrer-krank",["Der Lehrer ist krank.","Die 970 übernimmt."],["Setzt euch. Wir schreiben einen Test."],("Wer wäre bei euch","der Lehrer?","Markier ihn 👇"),"schule"),
("2026-12-29","20:30","mensa","salat",["Wenn es nur noch Salat gibt:"],["Ich hab Hunger.","Wir auch. Leider."],("Lieblingsessen","in der Mensa?","👇"),"mensa"),
("2026-12-30","18:30","pov","sitznachbar",["POV: Die 970 ist dein neuer Sitznachbar."],["Das ist mein Tisch.","Die Hälfte gehört dir."],("Wer ist dein","Sitznachbar?","Markier ihn 👇"),"schule"),
("2026-12-30","20:30","neu","armdruecken",["Der Neue fordert die 970 heraus.","Armdrücken."],["Bist du dir sicher?","Nein. Gar nicht."],("Wer gewinnt?","970 oder Neu?","👇"),"challenge"),
("2026-12-31","18:30","gruss","silvester",["Die 970 an Silvester.","Punkt Mitternacht."],["Frohes neues Jahr, Pfirsich."],("Was ist dein","Vorsatz für 2027?","👇"),"silvester"),
("2026-12-31","20:30","bank","schnee",["Die 970 hasst Schnee.","Eigentlich."],["Bauen wir einen Schneemann?","Aber einen großen."],("Schneemann oder","Schneeballschlacht?","👇"),"winter"),
("2027-01-01","18:30","zahl","zahl-2027",["Stopp. Das ist deine Zahl für 2027."],["Das ist doch unfair!"],("Welche Zahl","hast du?","Schreib sie 👇"),"neujahr"),
("2027-01-01","20:30","klasse","eltern",["Lehrer: Ich rufe heute eure Eltern an.","Ihre Zahlen:"],["Meine sind stolz auf mich."],("Wer hätte bei euch","am meisten Angst?","Ehrlich 👇"),"schule"),
("2027-01-02","18:30","erz","bei-null",["Was passiert bei 0?"],["Jeden Morgen geht die Zahl ein bisschen runter.","Bei den meisten merkt man es kaum.","Bei Pfirsich ging es schneller.","Und keiner hat ihr gesagt, warum."],("Was passiert","bei 0?","Deine Theorie 👇"),"geheimnis"),
("2027-01-02","20:30","mensa","geburtstag",["Wenn die 970 Geburtstag hat:"],["Bitte. Keiner singt.","Zu spät. Wir singen."],("Wann hast du","Geburtstag?","👇"),"geburtstag"),
("2027-01-03","18:30","pov","test-zurueck",["POV: Die 970 gibt dir den Test zurück."],["Du hast eine Eins.","Ich hab dir geholfen."],("Beste Note","dieses Jahr?","👇"),"schule"),
("2027-01-03","20:30","gruss","nachricht",["Die 970 hat dir geschrieben.","Um drei Uhr nachts."],["Bist du noch wach?"],("Was antwortest","du ihm?","👇"),"schule"),
("2027-01-04","18:30","gruss","erster-tag",["Erster Schultag 2027.","Die 970 ist schon da."],["Ihr seid spät dran."],("Wie war dein","erster Tag?","👇"),"schule"),
("2027-01-04","20:30","neu","freunde",["Die 970 und der Neue.","Jetzt Freunde?"],["Du darfst neben mir sitzen.","Wirklich? Danke!"],("Wer ist dein","bester Schulfreund?","Markier ihn 👇"),"freunde"),
("2027-01-05","18:30","klasse","referat",["Lehrer: Wer hält heute das Referat?","Ihre Zahlen:"],["Ich. Natürlich."],("Wer meldet sich","bei euch immer?","Markier ihn 👇"),"schule"),
("2027-01-05","20:30","bank","entschuldigung",["Die 970 hat sich noch nie entschuldigt.","Bis heute."],["Du hast mein Brot gegessen.","Tut mir leid. Hier, zwei."],("Wer schuldet dir","noch was?","Markier ihn 👇"),"schule"),
("2027-01-06","18:30","nacht","aufpassen",["Die 970 geht immer als Letzter."],["Warum gehst du nie nach Hause?","Wartest du auf jemanden?","Ich pass hier auf.","Geh lieber nach Hause."],("Worauf passt","er auf?","Theorien 👇"),"gruselig"),
("2027-01-06","20:30","mensa","pommes",["Wenn es Pommes gibt:"],["Die Schlange gehört mir.","Wir stehen seit acht Uhr."],("Pommes","oder Pizza?","👇"),"mensa"),
("2027-01-07","18:30","pov","zu-spaet",["POV: Du kommst zu spät. Die 970 sieht es."],["Zehn Minuten zu spät.","Ich hab nichts gesehen."],("Wer kommt bei euch","immer zu spät?","Markier ihn 👇"),"schule"),
("2027-01-07","20:30","zahl","montagslaune",["Stopp. Das ist deine Montagslaune."],["Ich will zurück ins Bett!"],("Welche Zahl","hast du heute?","👇"),"montag"),
("2027-01-08","18:30","klasse","klassenfahrt",["Lehrer: Wir fahren auf Klassenfahrt.","Ihre Zahlen:"],["Ich teile kein Zimmer."],("Mit wem teilst","du dein Zimmer?","👇"),"klassenfahrt"),
("2027-01-08","20:30","bank","pausenbrot",["Die 970 teilt nie.","Fast nie."],["Willst du was abhaben?","Nur heute."],("Mit wem teilst","du dein Pausenbrot?","👇"),"schule"),
]
assert len(L)==36
plan=[]
for i,(d,z,v,n,tit,red,en,tag) in enumerate(L):
    s=json.load(open(f'specs/{T[v]}.json')); s=copy.deepcopy(s)
    nr=15+i; s['name']=f'v{nr}-{n}'
    assert len(tit)==len(s['titel']),(n,len(s['titel']))
    for t,x in zip(s['titel'],tit):
        t['t']=x
        if v=='pov': t['pos']='unten'
    rs=[sh for sh in s['shots'] if 'rede' in sh]; assert len(rs)==len(red),(n,len(rs))
    for sh,x in zip(rs,red): sh['rede']['t']=x
    s['ende']={'gr1':en[0],'gr2':en[1],'kl':en[2]}
    json.dump(s,open(f'specs/v{nr}.json','w'),ensure_ascii=False,indent=1)
    plan.append(dict(datum=d,zeit=z,nr=nr,name=s['name'],titel=tit,rede=red,ende=en,tag=tag))
json.dump(plan,open('plan36.json','w'),ensure_ascii=False,indent=1)
print('ok')
