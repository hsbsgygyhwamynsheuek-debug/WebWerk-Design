# -*- coding: utf-8 -*-
"""Baut 5 Viral-Formate ohne Stimme: seite.html + ton.wav je Ordner.  python3 bau.py <name>"""
import json, sys, os, wave, numpy as np, random
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000

def finde(normal, anders, kopf, loesung, seed, suchzeit=8, sp=10, dx=96, fs=78):
    random.seed(seed); ar, ac = random.randint(2, 8), random.randint(0, sp - 1)
    return dict(modus='finde', kopf=kopf, unter='Wie schnell findest du es?', unten='Schreib die Sekunde in die Kommentare',
                loesung=loesung, normal=normal, anders=anders, ar=ar, ac=ac, sp=sp, ze=10, fs=fs, x0=(1080 - sp * dx) // 2, y0=420, dx=dx, dy=100,
                suchzeit=suchzeit, D=suchzeit + 2.2)

V = {
 'finde-6': finde('9', '6', 'Finde die 6', 'Hast du sie gefunden?', 6),
 'finde-schule': finde('SCHULE', 'SHCULE', 'Ein Wort ist falsch', 'Gefunden? Ehrlich?', 11, 9, sp=3, dx=320, fs=66),
 'stopp-10': dict(modus='stopp', kopf='Stoppe bei genau 10,00', unter='Tippe zum Stoppen', unten='Welche Zahl hast du? Schreib sie unten rein', bis=12.0, D=13.0),
 'nachbild': dict(modus='nachbild', kopf='Schau nur auf den Punkt', unter='Nicht blinzeln', unten='Gleich passiert etwas mit deinen Augen',
                  kopf2='Jetzt auf den Punkt!', unter2='Was siehst du?', unten2='Schreib es in die Kommentare',
                  farben=['#ffffff', '#00ffff', '#0033ff'], starr=15, D=21),
 'farbe': dict(modus='farbe', kopf='Finde die andere Farbe', unten='Bis zu welchem Level kommst du?', aufl=0.6, D=0),
}
# Farbtest: 6 Level, immer schwerer
random.seed(4); L = []; t = 0.3
for i, (n, d, dau) in enumerate([(3, 16, 2.2), (4, 11, 2.2), (5, 8, 2.4), (6, 6, 2.4), (7, 4, 2.6), (8, 3, 2.8)]):
    L.append(dict(n=n, d=d, h=random.choice([200, 140, 330, 30, 260, 170]), l=50, r=random.randint(0, n - 1), c=random.randint(0, n - 1), t=round(t, 2))); t += dau
V['farbe']['L'] = L; V['farbe']['D'] = round(t + 0.3, 2)

name = sys.argv[1]; C = V[name]; A = f'{H}/{name}'; os.makedirs(A, exist_ok=True)
open(f'{A}/seite.html', 'w').write(open(f'{H}/vorlage.html').read().replace('__C__', json.dumps(C, ensure_ascii=False)))

# ---------- Ton: leiser Beat + Ticken + Signal bei Aufloesung ----------
D = C['D']; N = int(D * SR); ts = np.arange(N) / SR; m = np.zeros(N)
def ton(t0, f, dau, vol, abkl):
    s = (ts >= t0) & (ts < t0 + dau); tt = ts[s] - t0; m[s] += vol * np.exp(-tt * abkl) * np.sin(2 * np.pi * f * tt) * np.clip(tt / 0.003, 0, 1)
def klick(t0, vol=0.35):
    s = (ts >= t0) & (ts < t0 + 0.04); tt = ts[s] - t0; m[s] += vol * np.exp(-tt * 160) * np.random.uniform(-1, 1, s.sum())
bpm = 110; b = 60 / bpm
for i in range(int(D / b) + 1):                                   # weicher Puls (Kick + Off-Beat-Hat)
    ton(i * b, 55, 0.35, 0.5, 9); klick(i * b + b / 2, 0.08)
for i in range(int(D / (b * 8)) + 1):                              # Akkordflaeche, leise
    for f in ([220, 277.2, 329.6] if i % 2 == 0 else [196, 246.9, 293.7]):
        s = (ts >= i * b * 8) & (ts < (i + 1) * b * 8); tt = ts[s] - i * b * 8; m[s] += 0.04 * np.sin(2 * np.pi * f * tt) * np.clip(tt / 0.5, 0, 1)
mo = C['modus']
if mo == 'finde':
    for s in range(int(C['suchzeit'])): klick(s, 0.45); ton(s, 1800, 0.05, 0.12, 60)
    ton(C['suchzeit'], 880, 0.8, 0.35, 5); ton(C['suchzeit'] + 0.12, 1318.5, 0.8, 0.3, 5)
if mo == 'stopp':
    for s in range(int(C['bis']) + 1): klick(s, 0.4)
    ton(C['bis'], 220, 0.6, 0.5, 6)
if mo == 'nachbild':
    for s in range(C['starr']): klick(s, 0.3)
    ton(C['starr'], 660, 1.2, 0.35, 3); ton(C['starr'], 990, 1.2, 0.25, 3)
if mo == 'farbe':
    for x in C['L']:
        ton(x['t'], 1200, 0.08, 0.15, 40)
        nx = [y['t'] for y in C['L'] if y['t'] > x['t']]; e = nx[0] if nx else D - 0.3
        ton(e - C['aufl'], 1046.5, 0.5, 0.3, 7)
m *= np.clip((D - ts) / 0.3, 0, 1); m = m / np.abs(m).max() * 0.8
with wave.open(f'{A}/ton.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 32767).astype('<i2').tobytes())
print(name, D)
