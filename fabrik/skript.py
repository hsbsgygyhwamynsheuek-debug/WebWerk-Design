# -*- coding: utf-8 -*-
"""Agent 2 – Skript: schreibt fabrik/heute/skript.json aus daten.json.
Regeln: nur Zahlen aus daten.json, keine erfundenen Gruende fuer Kursbewegungen, keine Kauf-/Verkaufsempfehlung."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(f'{H}/heute/daten.json'))
f = lambda p: f"{abs(p):.1f}".replace('.0', '').replace('.', ' Komma ')
w = lambda p: ('plus ' if p > 0 else 'minus ') + f(p) + ' Prozent'
t = d['groesste_bewegung']
s = {'thema': 'Was ist ein Hebel?', 'saetze': [
 {'szene': 'hook', 'text': f"{t[0]['name']} {w(t[0]['prozent'])}. Das ist heute an der Börse los.", 'wert': t[0]['symbol']},
 {'szene': 'liste', 'text': f"{t[1]['name']} {w(t[1]['prozent'])}, {t[2]['name']} {w(t[2]['prozent'])}."},
 {'szene': 'hebel1', 'text': 'Und jetzt kurz erklärt: Was ist eigentlich ein Hebel?'},
 {'szene': 'hebel2', 'text': 'Mit Hebel zehn bewegst du zehnmal so viel Geld, wie du einsetzt.'},
 {'szene': 'hebel3', 'text': 'Steigt die Aktie um fünf Prozent, machst du fünfzig Prozent Gewinn.'},
 {'szene': 'hebel4', 'text': 'Fällt sie um zehn Prozent, ist dein ganzes Geld weg.'},
 {'szene': 'ende', 'text': 'Folg mir für das tägliche Börsen-Update.'}]}
for x in s['saetze']: x['sprich'] = x['text'].replace('SAP', 'S A P')
json.dump(s, open(f'{H}/heute/skript.json', 'w'), ensure_ascii=False, indent=1); print('skript ok')
