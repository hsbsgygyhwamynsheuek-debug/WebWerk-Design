# -*- coding: utf-8 -*-
"""Agent 5 – Pruefer: blockiert das Video, wenn etwas nicht stimmt. Rueckgabe 1 = nicht posten."""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(f'{H}/heute/daten.json')); s = json.load(open(f'{H}/heute/skript.json'))
mp4 = f"{H}/fertig/{d['datum']}-boerse.mp4"; fehler = []
if not os.path.exists(mp4): fehler.append('Video fehlt')
else:
    p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type', '-of', 'json', mp4], capture_output=True, text=True).stdout)
    dau = float(p['format']['duration']); typen = [x['codec_type'] for x in p['streams']]
    if not 12 <= dau <= 45: fehler.append(f'Laenge {dau:.1f} s')
    if 'audio' not in typen: fehler.append('kein Ton')
# jede genannte Prozentzahl muss in den Daten vorkommen
erlaubt = {f"{abs(k['prozent']):.1f}".replace('.0', '').replace('.', ' Komma ') for k in d['kurse']}
for x in s['saetze'][:2]:
    for z in re.findall(r'(\d+(?: Komma \d)?) Prozent', x['text']):
        if z not in erlaubt: fehler.append(f'Zahl nicht belegt: {z}')
verboten = ['kaufen', 'verkaufen', 'jetzt einsteigen', 'garantiert', 'sicherer gewinn', 'tipp']
for x in s['saetze']:
    for v in verboten:
        if v in x['text'].lower(): fehler.append(f'verbotenes Wort: {v}')
print('OK – darf gepostet werden' if not fehler else 'STOPP: ' + '; '.join(fehler)); sys.exit(1 if fehler else 0)
